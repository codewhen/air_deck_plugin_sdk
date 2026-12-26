#include "decksdk.hpp"
#include "com_example_counter_counter.hpp"

class CounterReader : public decksdk::DeckPlugin {
    decksdk::Host* host = nullptr;
public:
    void init(decksdk::Host& source) override { host = &source; }
    std::vector<decksdk::Button> catalog() override {
        return {{"counter.read", "Read Counter", "plugins", 1, 1, "read",
                 "com.example.counter-button", true, false}};
    }
    void invoke(const std::string&, const std::string&, const std::string&, const std::string&) override {
        airdeck::com_example_counter_counter::Client client{*host};
        if (client.getCount({}).value != 42)
            throw std::runtime_error("Unexpected counter result");
    }
};

int main() {
    CounterReader plugin;
    decksdk::run(plugin);
}
