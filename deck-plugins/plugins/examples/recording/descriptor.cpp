#include <export.hpp>
#include <iostream>

struct Recording {
    bool active{};
    bool paused{};
    std::string lastError;
};
AIRDECK_EXPORT(Recording, active, paused)

int main() {
    std::cout << airdeck_listener("com.example.recorder.state", "1.0.0",
        "recording", "Recording", "Read recording status", Recording{}).dump(2);
}
