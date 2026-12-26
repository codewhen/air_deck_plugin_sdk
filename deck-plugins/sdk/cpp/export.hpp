#pragma once
#include <nlohmann/json.hpp>
#include <type_traits>

// Generate wire serialization and the local descriptor from the same field list.
#define AIRDECK_EXPORT(T, ...) \
    NLOHMANN_DEFINE_TYPE_NON_INTRUSIVE(T, __VA_ARGS__) \
    inline nlohmann::json airdeck_schema(const T& sample) { \
        nlohmann::json fields = sample; \
        auto properties = nlohmann::json::object(); \
        auto required = nlohmann::json::array(); \
        for (const auto& entry : fields.items()) { \
            const auto& v = entry.value(); \
            if (!v.is_primitive() || v.is_null() || v.is_binary()) \
                throw std::invalid_argument("Expected a scalar export"); \
            properties[entry.key()] = {{"type", v.is_number_integer() ? "integer" : v.type_name()}}; \
            required.push_back(entry.key()); \
        } \
        return {{"type","object"},{"properties",properties},{"required",required},{"additionalProperties",false}}; \
    }

// Called by the author's local descriptor executable at packaging time.
template<typename T>
nlohmann::json airdeck_listener(std::string id, std::string version,
                              std::string topic, std::string type,
                              std::string description, const T& sample) {
    auto permission = id + "." + topic + ".read";
    return {{"id",id},{"version",version},{"permissions",{{permission,description}}},
            {"types",{{type,airdeck_schema(sample)}}},{"methods",nlohmann::json::object()},
            {"topics",{{topic,{{"type",type},{"permissions",{permission}}}}}}};
}
