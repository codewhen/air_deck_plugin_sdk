#include "decksdk.hpp"
#include "com_example_counter_counter.hpp"
namespace counter = airdeck::com_example_counter_counter;

struct Counter : counter::Provider {
    counter::Count getCount(counter::Empty) override { return {42}; }
};

class ProviderPlugin : public decksdk::DeckPlugin {
    Counter provider;
public:
    void init(decksdk::Host& host) override {
        host.provide("com.example.counter.counter", [this](auto method, auto value) {
            return counter::dispatch(provider, method, value);
        });
    }
    std::vector<decksdk::Button> catalog() override { return {}; }
    void invoke(const std::string&, const std::string&, const std::string&, const std::string&) override {}
};
int main() {
    ProviderPlugin plugin;
    decksdk::run(plugin);
}
