# Structure: item_id -> {"gaming": {"game@setting": fps}}
GAMING_BENCHMARKS = {
    "rtx-5090": {
        "gaming": {
            "cyberpunk_1080p_ultra": 218,
            "cyberpunk_1440p_ultra": 176,
            "cyberpunk_4k_ultra": 102,
            "fortnite_1080p_epic": 360,
            "fortnite_1440p_epic": 290,
            "fortnite_4k_epic": 165,
            "cod_warzone_1440p_high": 245,
        }
    },
    "rtx-5080": {
        "gaming": {
            "cyberpunk_1080p_ultra": 176,
            "cyberpunk_1440p_ultra": 138,
            "cyberpunk_4k_ultra": 74,
            "fortnite_1080p_epic": 310,
            "fortnite_1440p_epic": 240,
            "fortnite_4k_epic": 128,
            "cod_warzone_1440p_high": 205,
        }
    },
    "rx-9070-xt": {
        "gaming": {
            "cyberpunk_1080p_ultra": 168,
            "cyberpunk_1440p_ultra": 132,
            "cyberpunk_4k_ultra": 68,
            "fortnite_1080p_epic": 295,
            "fortnite_1440p_epic": 228,
            "fortnite_4k_epic": 118,
            "cod_warzone_1440p_high": 198,
        }
    },
    # ... add the rest of your AMD/Intel GPU ids the same way
}
