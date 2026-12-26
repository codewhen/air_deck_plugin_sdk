import json, subprocess,select
p=subprocess.Popen(['build/playback'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
def send(**x):
    print(json.dumps(x),file=p.stdin,flush=True)
def read(stream):
    assert select.select([stream],[],[],3)[0]
    return stream.readline().strip()
call=json.loads(read(p.stdout))
assert call['action']=='getPlayback'
send(op='capability.result',ipc_id=call['ipc_id'],value=dict(status='paused',available=True))
assert 'paused' in read(p.stderr)
sub=json.loads(read(p.stdout))
assert sub['topic']=='playback'
key=sub['ipc_id']
send(op='capability.result',ipc_id=key)
def emit():
    send(op='capability.state',ipc_id=key,value=dict(value=dict(status='playing',available=True)))
emit()
assert 'playing' in read(p.stderr)
send(op='invoke',action='stop',ipc_id='stop')
assert json.loads(read(p.stdout))['op']=='capability.unsubscribe'
emit()
p.stdin.close()
assert p.wait(timeout=5)==0 and p.stderr.read()==''
print('Playback read, update and cancellation passed')
