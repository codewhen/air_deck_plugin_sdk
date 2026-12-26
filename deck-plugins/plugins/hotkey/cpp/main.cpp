#include <decksdk.hpp>
#include "../../../../capabilities/generated/cpp/keyboard.hpp"

class Plugin : public decksdk::DeckPlugin {
    decksdk::Host* host = nullptr;
public:
    void init(decksdk::Host& h) override { host = &h; }

    std::vector<decksdk::Button> catalog() override {
        return {{"hotkey.combo", "Keyboard Shortcut", "keyboard", 1, 1, "combo", "com.airdeck.hotkey", true, false}};
    }

    void invoke(const std::string&, const std::string& action,
                const std::string& body, const std::string& payload) override {
        auto decode = [](const std::string& raw) {
            auto value = decksdk::json::parse(raw, nullptr, false);
            return value.is_object() ? value : decksdk::json::object();
        };
        auto args = decode(body);
        if (args.value("combo", "").empty())
            args.update(decode(payload));
        std::string target;
        for (auto key : {"combo", "target"}) {
            target = args.value(key, "");
            if (!target.empty()) break;
        }
        airdeck::keyboard::Client client{*host};
        client.hotkey({target.empty() ? action : target});
    }
};

int main() {
    Plugin plugin;
    decksdk::run(plugin);
}
