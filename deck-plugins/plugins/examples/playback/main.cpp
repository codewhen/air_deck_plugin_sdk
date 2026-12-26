#include <airdeck/decksdk.hpp>
#include <airdeck/media.hpp>

class Player : public decksdk::DeckPlugin {
    std::function<void()> cancel;
    static void update(airdeck::media::Playback state) {
        std::cerr << "Playback: " << airdeck::media::json(state.status) << std::endl;
    }
public:
    void init(decksdk::Host& host) override {
        airdeck::media::Client media{host};
        update(media.getPlayback({}));
        cancel = media.subscribePlayback(update);
    }
    std::vector<decksdk::Button> catalog() override { return {}; }
    void invoke(const std::string&, const std::string& action,
                const std::string&, const std::string&) override {
        if (action == "stop" && cancel) cancel();
    }
};
int main() {
    Player player;
    decksdk::run(player);
}
