"""Verify the C++ SDK against Helper requests and listener updates."""
import json,os,pathlib,queue,threading,subprocess,tempfile,unittest
ROOT=pathlib.Path(__file__).resolve().parents[2]; FIX=ROOT/'capabilities/tests/fixtures'
class SDKIntegration(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.tmp=tempfile.TemporaryDirectory();cls.out=pathlib.Path(cls.tmp.name)
  subprocess.run(['c++','-std=c++17','-I',str(ROOT/'deck-plugins/sdk/cpp'),'-I',str(ROOT/'deck-plugins/sdk/cpp/vendor'),str(FIX/'plugin.cpp'),'-o',str(cls.out/('cpp-plugin.exe' if os.name=='nt' else 'cpp-plugin'))],check=True)
 @classmethod
 def tearDownClass(cls):cls.tmp.cleanup()
 def exercise(self,command):
  p=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
  def send(v):p.stdin.write(json.dumps(v)+'\n');p.stdin.flush()
  messages=queue.Queue()
  def read():
   for line in p.stdout:messages.put(line)
  reader=threading.Thread(target=read,daemon=True);reader.start()
  def receive():
   try:return json.loads(messages.get(timeout=6))
   except queue.Empty:self.fail('SDK deadlocked')
  try:
   p.stdin.write('not JSON\n[]\n{"op":[]}\n');p.stdin.flush()
   send({'op':'invoke','ipc_id':'invoke-1','action':'test','payload':{}});q=receive();self.assertEqual(q['op'],'capability.call');self.assertEqual(q['capability'],'core.media');self.assertEqual(q['action'],'getPlayback');self.assertEqual(q['payload'],{})
   send({'op':'capability.result','ipc_id':q['ipc_id'],'value':{'status':'playing','available':True}});r=receive();self.assertEqual(r['op'],'ok',r);self.assertEqual(r['ipc_id'],'invoke-1')
   send({'op':'invoke','ipc_id':'invoke-denied','action':'test','payload':{}});q=receive()
   send({'op':'capability.result','ipc_id':q['ipc_id'],'code':'permission_denied','error':'Not granted'});r=receive()
   if r['op']=='capability.cancel':r=receive()
   self.assertEqual(r['op'],'error',r);self.assertEqual(r['code'],'permission_denied');self.assertEqual(r['ipc_id'],'invoke-denied')
   send({'op':'invoke','ipc_id':'invoke-state','action':'subscribe','payload':{}});q=receive();self.assertEqual(q['op'],'capability.subscribe')
   send({'op':'capability.result','ipc_id':q['ipc_id'],'value':{}})
   send({'op':'capability.state','ipc_id':q['ipc_id'],'value':{'capability':'core.media','topic':'playback','value':{'status':'playing','available':True},'revision':1,'captured_at_ms':1}})
   r=receive()
   if r['op']=='capability.unsubscribe':r=receive()
   self.assertEqual(r['op'],'ok',r);self.assertEqual(r['ipc_id'],'invoke-state')

  finally:p.stdin.close();p.wait(timeout=6);reader.join(timeout=1);p.stdout.close();p.stderr.close()
 def test_cpp(self):self.exercise([str(self.out/('cpp-plugin.exe' if os.name=='nt' else 'cpp-plugin'))])
