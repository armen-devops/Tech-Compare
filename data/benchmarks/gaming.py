# data/benchmarks/gaming.py
# Structure: item_id -> {"gaming": {test_key: fps}}
# Values are approximate average FPS, curated for comparison purposes.

GAMING_BENCHMARKS = {
    # ===================== NVIDIA =====================
    "rtx-5090": {
        "gaming": {
            "cs2_1080p_ultra": 640, "cs2_1440p_ultra": 520, "cs2_4k_ultra": 320,
            "minecraft_1080p_ultra": 720, "minecraft_1440p_ultra": 560, "minecraft_4k_ultra": 340,
            "fc27_1080p_ultra": 260, "fc27_1440p_ultra": 200, "fc27_4k_ultra": 120,
            "f1_25_1080p_ultra": 280, "f1_25_1440p_ultra": 220, "f1_25_4k_ultra": 135,
            "cod_warzone_1440p_high": 245,
            "valorant_1080p_ultra": 850, "valorant_1440p_ultra": 720, "valorant_4k_ultra": 460,
            "gta5_1080p_ultra": 220, "gta5_1440p_ultra": 190, "gta5_4k_ultra": 130,
            "dota2_1080p_ultra": 420, "dota2_1440p_ultra": 360, "dota2_4k_ultra": 240,
            "rdr2_1080p_ultra": 210, "rdr2_1440p_ultra": 175, "rdr2_4k_ultra": 105,
        }
    },
    "rtx-5080": {
        "gaming": {
            "cs2_1080p_ultra": 560, "cs2_1440p_ultra": 440, "cs2_4k_ultra": 260,
            "minecraft_1080p_ultra": 640, "minecraft_1440p_ultra": 490, "minecraft_4k_ultra": 290,
            "fc27_1080p_ultra": 220, "fc27_1440p_ultra": 168, "fc27_4k_ultra": 96,
            "f1_25_1080p_ultra": 240, "f1_25_1440p_ultra": 186, "f1_25_4k_ultra": 108,
            "cod_warzone_1440p_high": 205,
            "valorant_1080p_ultra": 760, "valorant_1440p_ultra": 640, "valorant_4k_ultra": 400,
            "gta5_1080p_ultra": 195, "gta5_1440p_ultra": 168, "gta5_4k_ultra": 112,
            "dota2_1080p_ultra": 380, "dota2_1440p_ultra": 320, "dota2_4k_ultra": 210,
            "rdr2_1080p_ultra": 185, "rdr2_1440p_ultra": 152, "rdr2_4k_ultra": 90,
        }
    },
    "rtx-5070-ti": {
        "gaming": {
            "cs2_1080p_ultra": 520, "cs2_1440p_ultra": 400, "cs2_4k_ultra": 230,
            "minecraft_1080p_ultra": 600, "minecraft_1440p_ultra": 460, "minecraft_4k_ultra": 270,
            "fc27_1080p_ultra": 200, "fc27_1440p_ultra": 152, "fc27_4k_ultra": 84,
            "f1_25_1080p_ultra": 220, "f1_25_1440p_ultra": 170, "f1_25_4k_ultra": 98,
            "cod_warzone_1440p_high": 188,
            "valorant_1080p_ultra": 700, "valorant_1440p_ultra": 580, "valorant_4k_ultra": 360,
            "gta5_1080p_ultra": 180, "gta5_1440p_ultra": 154, "gta5_4k_ultra": 102,
            "dota2_1080p_ultra": 350, "dota2_1440p_ultra": 296, "dota2_4k_ultra": 192,
            "rdr2_1080p_ultra": 170, "rdr2_1440p_ultra": 138, "rdr2_4k_ultra": 82,
        }
    },
    "rtx-5070": {
        "gaming": {
            "cs2_1080p_ultra": 460, "cs2_1440p_ultra": 350, "cs2_4k_ultra": 195,
            "minecraft_1080p_ultra": 540, "minecraft_1440p_ultra": 410, "minecraft_4k_ultra": 235,
            "fc27_1080p_ultra": 172, "fc27_1440p_ultra": 128, "fc27_4k_ultra": 68,
            "f1_25_1080p_ultra": 192, "f1_25_1440p_ultra": 146, "f1_25_4k_ultra": 82,
            "cod_warzone_1440p_high": 160,
            "valorant_1080p_ultra": 620, "valorant_1440p_ultra": 500, "valorant_4k_ultra": 300,
            "gta5_1080p_ultra": 158, "gta5_1440p_ultra": 132, "gta5_4k_ultra": 84,
            "dota2_1080p_ultra": 310, "dota2_1440p_ultra": 256, "dota2_4k_ultra": 162,
            "rdr2_1080p_ultra": 146, "rdr2_1440p_ultra": 118, "rdr2_4k_ultra": 68,
        }
    },
    "rtx-5060-ti": {
        "gaming": {
            "cs2_1080p_ultra": 400, "cs2_1440p_ultra": 300, "cs2_4k_ultra": 160,
            "minecraft_1080p_ultra": 480, "minecraft_1440p_ultra": 360, "minecraft_4k_ultra": 200,
            "fc27_1080p_ultra": 146, "fc27_1440p_ultra": 106, "fc27_4k_ultra": 54,
            "f1_25_1080p_ultra": 164, "f1_25_1440p_ultra": 124, "f1_25_4k_ultra": 68,
            "cod_warzone_1440p_high": 136,
            "valorant_1080p_ultra": 540, "valorant_1440p_ultra": 430, "valorant_4k_ultra": 250,
            "gta5_1080p_ultra": 138, "gta5_1440p_ultra": 114, "gta5_4k_ultra": 70,
            "dota2_1080p_ultra": 270, "dota2_1440p_ultra": 220, "dota2_4k_ultra": 136,
            "rdr2_1080p_ultra": 126, "rdr2_1440p_ultra": 98, "rdr2_4k_ultra": 54,
        }
    },
    "rtx-5060": {
        "gaming": {
            "cs2_1080p_ultra": 360, "cs2_1440p_ultra": 260, "cs2_4k_ultra": 135,
            "minecraft_1080p_ultra": 430, "minecraft_1440p_ultra": 320, "minecraft_4k_ultra": 175,
            "fc27_1080p_ultra": 122, "fc27_1440p_ultra": 88, "fc27_4k_ultra": 44,
            "f1_25_1080p_ultra": 140, "f1_25_1440p_ultra": 104, "f1_25_4k_ultra": 56,
            "cod_warzone_1440p_high": 116,
            "valorant_1080p_ultra": 480, "valorant_1440p_ultra": 380, "valorant_4k_ultra": 215,
            "gta5_1080p_ultra": 122, "gta5_1440p_ultra": 100, "gta5_4k_ultra": 60,
            "dota2_1080p_ultra": 240, "dota2_1440p_ultra": 196, "dota2_4k_ultra": 118,
            "rdr2_1080p_ultra": 110, "rdr2_1440p_ultra": 84, "rdr2_4k_ultra": 46,
        }
    },
    "rtx-5050": {
        "gaming": {
            "cs2_1080p_ultra": 300, "cs2_1440p_ultra": 210, "cs2_4k_ultra": 108,
            "minecraft_1080p_ultra": 370, "minecraft_1440p_ultra": 270, "minecraft_4k_ultra": 145,
            "fc27_1080p_ultra": 100, "fc27_1440p_ultra": 70, "fc27_4k_ultra": 34,
            "f1_25_1080p_ultra": 118, "f1_25_1440p_ultra": 86, "f1_25_4k_ultra": 46,
            "cod_warzone_1440p_high": 98,
            "valorant_1080p_ultra": 410, "valorant_1440p_ultra": 320, "valorant_4k_ultra": 180,
            "gta5_1080p_ultra": 102, "gta5_1440p_ultra": 82, "gta5_4k_ultra": 48,
            "dota2_1080p_ultra": 200, "dota2_1440p_ultra": 162, "dota2_4k_ultra": 96,
            "rdr2_1080p_ultra": 92, "rdr2_1440p_ultra": 68, "rdr2_4k_ultra": 36,
        }
    },
    "rtx-4090": {
        "gaming": {
            "cs2_1080p_ultra": 600, "cs2_1440p_ultra": 470, "cs2_4k_ultra": 280,
            "minecraft_1080p_ultra": 680, "minecraft_1440p_ultra": 520, "minecraft_4k_ultra": 310,
            "fc27_1080p_ultra": 236, "fc27_1440p_ultra": 180, "fc27_4k_ultra": 104,
            "f1_25_1080p_ultra": 256, "f1_25_1440p_ultra": 200, "f1_25_4k_ultra": 118,
            "cod_warzone_1440p_high": 228,
            "valorant_1080p_ultra": 800, "valorant_1440p_ultra": 680, "valorant_4k_ultra": 430,
            "gta5_1080p_ultra": 208, "gta5_1440p_ultra": 180, "gta5_4k_ultra": 122,
            "dota2_1080p_ultra": 400, "dota2_1440p_ultra": 340, "dota2_4k_ultra": 226,
            "rdr2_1080p_ultra": 198, "rdr2_1440p_ultra": 162, "rdr2_4k_ultra": 98,
        }
    },
    "rtx-4080-super": {
        "gaming": {
            "cs2_1080p_ultra": 540, "cs2_1440p_ultra": 420, "cs2_4k_ultra": 245,
            "minecraft_1080p_ultra": 620, "minecraft_1440p_ultra": 470, "minecraft_4k_ultra": 280,
            "fc27_1080p_ultra": 212, "fc27_1440p_ultra": 160, "fc27_4k_ultra": 90,
            "f1_25_1080p_ultra": 232, "f1_25_1440p_ultra": 178, "f1_25_4k_ultra": 102,
            "cod_warzone_1440p_high": 198,
            "valorant_1080p_ultra": 720, "valorant_1440p_ultra": 600, "valorant_4k_ultra": 375,
            "gta5_1080p_ultra": 186, "gta5_1440p_ultra": 160, "gta5_4k_ultra": 106,
            "dota2_1080p_ultra": 360, "dota2_1440p_ultra": 302, "dota2_4k_ultra": 198,
            "rdr2_1080p_ultra": 176, "rdr2_1440p_ultra": 144, "rdr2_4k_ultra": 86,
        }
    },
    "rtx-4080": {
        "gaming": {
            "cs2_1080p_ultra": 530, "cs2_1440p_ultra": 410, "cs2_4k_ultra": 238,
            "minecraft_1080p_ultra": 610, "minecraft_1440p_ultra": 460, "minecraft_4k_ultra": 275,
            "fc27_1080p_ultra": 206, "fc27_1440p_ultra": 155, "fc27_4k_ultra": 87,
            "f1_25_1080p_ultra": 226, "f1_25_1440p_ultra": 173, "f1_25_4k_ultra": 99,
            "cod_warzone_1440p_high": 192,
            "valorant_1080p_ultra": 710, "valorant_1440p_ultra": 590, "valorant_4k_ultra": 368,
            "gta5_1080p_ultra": 182, "gta5_1440p_ultra": 157, "gta5_4k_ultra": 104,
            "dota2_1080p_ultra": 355, "dota2_1440p_ultra": 298, "dota2_4k_ultra": 194,
            "rdr2_1080p_ultra": 172, "rdr2_1440p_ultra": 141, "rdr2_4k_ultra": 84,
        }
    },
    "rtx-4070-ti-super": {
        "gaming": {
            "cs2_1080p_ultra": 500, "cs2_1440p_ultra": 380, "cs2_4k_ultra": 218,
            "minecraft_1080p_ultra": 580, "minecraft_1440p_ultra": 440, "minecraft_4k_ultra": 260,
            "fc27_1080p_ultra": 192, "fc27_1440p_ultra": 144, "fc27_4k_ultra": 78,
            "f1_25_1080p_ultra": 212, "f1_25_1440p_ultra": 162, "f1_25_4k_ultra": 92,
            "cod_warzone_1440p_high": 180,
            "valorant_1080p_ultra": 670, "valorant_1440p_ultra": 550, "valorant_4k_ultra": 340,
            "gta5_1080p_ultra": 172, "gta5_1440p_ultra": 146, "gta5_4k_ultra": 96,
            "dota2_1080p_ultra": 335, "dota2_1440p_ultra": 280, "dota2_4k_ultra": 180,
            "rdr2_1080p_ultra": 162, "rdr2_1440p_ultra": 132, "rdr2_4k_ultra": 78,
        }
    },
    "rtx-4070": {
        "gaming": {
            "cs2_1080p_ultra": 430, "cs2_1440p_ultra": 320, "cs2_4k_ultra": 175,
            "minecraft_1080p_ultra": 510, "minecraft_1440p_ultra": 380, "minecraft_4k_ultra": 215,
            "fc27_1080p_ultra": 160, "fc27_1440p_ultra": 118, "fc27_4k_ultra": 62,
            "f1_25_1080p_ultra": 178, "f1_25_1440p_ultra": 134, "f1_25_4k_ultra": 74,
            "cod_warzone_1440p_high": 150,
            "valorant_1080p_ultra": 580, "valorant_1440p_ultra": 460, "valorant_4k_ultra": 275,
            "gta5_1080p_ultra": 148, "gta5_1440p_ultra": 124, "gta5_4k_ultra": 78,
            "dota2_1080p_ultra": 290, "dota2_1440p_ultra": 238, "dota2_4k_ultra": 150,
            "rdr2_1080p_ultra": 136, "rdr2_1440p_ultra": 108, "rdr2_4k_ultra": 62,
        }
    },
    "rtx-4060-ti": {
        "gaming": {
            "cs2_1080p_ultra": 380, "cs2_1440p_ultra": 280, "cs2_4k_ultra": 148,
            "minecraft_1080p_ultra": 455, "minecraft_1440p_ultra": 340, "minecraft_4k_ultra": 188,
            "fc27_1080p_ultra": 136, "fc27_1440p_ultra": 98, "fc27_4k_ultra": 50,
            "f1_25_1080p_ultra": 152, "f1_25_1440p_ultra": 114, "f1_25_4k_ultra": 62,
            "cod_warzone_1440p_high": 122,
            "valorant_1080p_ultra": 510, "valorant_1440p_ultra": 400, "valorant_4k_ultra": 230,
            "gta5_1080p_ultra": 128, "gta5_1440p_ultra": 106, "gta5_4k_ultra": 64,
            "dota2_1080p_ultra": 252, "dota2_1440p_ultra": 204, "dota2_4k_ultra": 124,
            "rdr2_1080p_ultra": 116, "rdr2_1440p_ultra": 90, "rdr2_4k_ultra": 50,
        }
    },
    "rtx-4060": {
        "gaming": {
            "cs2_1080p_ultra": 340, "cs2_1440p_ultra": 245, "cs2_4k_ultra": 125,
            "minecraft_1080p_ultra": 410, "minecraft_1440p_ultra": 300, "minecraft_4k_ultra": 165,
            "fc27_1080p_ultra": 114, "fc27_1440p_ultra": 82, "fc27_4k_ultra": 40,
            "f1_25_1080p_ultra": 130, "f1_25_1440p_ultra": 96, "f1_25_4k_ultra": 52,
            "cod_warzone_1440p_high": 108,
            "valorant_1080p_ultra": 455, "valorant_1440p_ultra": 350, "valorant_4k_ultra": 195,
            "gta5_1080p_ultra": 114, "gta5_1440p_ultra": 92, "gta5_4k_ultra": 54,
            "dota2_1080p_ultra": 224, "dota2_1440p_ultra": 180, "dota2_4k_ultra": 106,
            "rdr2_1080p_ultra": 102, "rdr2_1440p_ultra": 78, "rdr2_4k_ultra": 42,
        }
    },
    "rtx-3090": {
        "gaming": {
            "cs2_1080p_ultra": 480, "cs2_1440p_ultra": 360, "cs2_4k_ultra": 200,
            "minecraft_1080p_ultra": 560, "minecraft_1440p_ultra": 420, "minecraft_4k_ultra": 245,
            "fc27_1080p_ultra": 180, "fc27_1440p_ultra": 136, "fc27_4k_ultra": 72,
            "f1_25_1080p_ultra": 198, "f1_25_1440p_ultra": 152, "f1_25_4k_ultra": 86,
            "cod_warzone_1440p_high": 176,
            "valorant_1080p_ultra": 640, "valorant_1440p_ultra": 520, "valorant_4k_ultra": 315,
            "gta5_1080p_ultra": 166, "gta5_1440p_ultra": 140, "gta5_4k_ultra": 90,
            "dota2_1080p_ultra": 322, "dota2_1440p_ultra": 266, "dota2_4k_ultra": 170,
            "rdr2_1080p_ultra": 156, "rdr2_1440p_ultra": 126, "rdr2_4k_ultra": 72,
        }
    },
    "rtx-3080": {
        "gaming": {
            "cs2_1080p_ultra": 440, "cs2_1440p_ultra": 330, "cs2_4k_ultra": 180,
            "minecraft_1080p_ultra": 520, "minecraft_1440p_ultra": 390, "minecraft_4k_ultra": 222,
            "fc27_1080p_ultra": 162, "fc27_1440p_ultra": 120, "fc27_4k_ultra": 62,
            "f1_25_1080p_ultra": 180, "f1_25_1440p_ultra": 136, "f1_25_4k_ultra": 76,
            "cod_warzone_1440p_high": 158,
            "valorant_1080p_ultra": 590, "valorant_1440p_ultra": 470, "valorant_4k_ultra": 282,
            "gta5_1080p_ultra": 150, "gta5_1440p_ultra": 126, "gta5_4k_ultra": 80,
            "dota2_1080p_ultra": 295, "dota2_1440p_ultra": 242, "dota2_4k_ultra": 152,
            "rdr2_1080p_ultra": 140, "rdr2_1440p_ultra": 112, "rdr2_4k_ultra": 64,
        }
    },
    "rtx-3070": {
        "gaming": {
            "cs2_1080p_ultra": 380, "cs2_1440p_ultra": 280, "cs2_4k_ultra": 148,
            "minecraft_1080p_ultra": 460, "minecraft_1440p_ultra": 340, "minecraft_4k_ultra": 188,
            "fc27_1080p_ultra": 136, "fc27_1440p_ultra": 98, "fc27_4k_ultra": 50,
            "f1_25_1080p_ultra": 154, "f1_25_1440p_ultra": 114, "f1_25_4k_ultra": 62,
            "cod_warzone_1440p_high": 128,
            "valorant_1080p_ultra": 510, "valorant_1440p_ultra": 400, "valorant_4k_ultra": 230,
            "gta5_1080p_ultra": 128, "gta5_1440p_ultra": 106, "gta5_4k_ultra": 64,
            "dota2_1080p_ultra": 252, "dota2_1440p_ultra": 204, "dota2_4k_ultra": 124,
            "rdr2_1080p_ultra": 116, "rdr2_1440p_ultra": 90, "rdr2_4k_ultra": 50,
        }
    },
    "rtx-3060": {
        "gaming": {
            "cs2_1080p_ultra": 320, "cs2_1440p_ultra": 230, "cs2_4k_ultra": 116,
            "minecraft_1080p_ultra": 400, "minecraft_1440p_ultra": 292, "minecraft_4k_ultra": 158,
            "fc27_1080p_ultra": 110, "fc27_1440p_ultra": 78, "fc27_4k_ultra": 38,
            "f1_25_1080p_ultra": 128, "f1_25_1440p_ultra": 94, "f1_25_4k_ultra": 50,
            "cod_warzone_1440p_high": 100,
            "valorant_1080p_ultra": 430, "valorant_1440p_ultra": 330, "valorant_4k_ultra": 185,
            "gta5_1080p_ultra": 108, "gta5_1440p_ultra": 86, "gta5_4k_ultra": 50,
            "dota2_1080p_ultra": 212, "dota2_1440p_ultra": 168, "dota2_4k_ultra": 100,
            "rdr2_1080p_ultra": 96, "rdr2_1440p_ultra": 72, "rdr2_4k_ultra": 38,
        }
    },
    "rtx-2080-ti": {
        "gaming": {
            "cs2_1080p_ultra": 360, "cs2_1440p_ultra": 260, "cs2_4k_ultra": 132,
            "minecraft_1080p_ultra": 440, "minecraft_1440p_ultra": 322, "minecraft_4k_ultra": 176,
            "fc27_1080p_ultra": 126, "fc27_1440p_ultra": 90, "fc27_4k_ultra": 44,
            "f1_25_1080p_ultra": 144, "f1_25_1440p_ultra": 106, "f1_25_4k_ultra": 58,
            "cod_warzone_1440p_high": 118,
            "valorant_1080p_ultra": 480, "valorant_1440p_ultra": 375, "valorant_4k_ultra": 210,
            "gta5_1080p_ultra": 120, "gta5_1440p_ultra": 98, "gta5_4k_ultra": 58,
            "dota2_1080p_ultra": 236, "dota2_1440p_ultra": 190, "dota2_4k_ultra": 112,
            "rdr2_1080p_ultra": 108, "rdr2_1440p_ultra": 82, "rdr2_4k_ultra": 44,
        }
    },
    "gtx-1080-ti": {
        "gaming": {
            "cs2_1080p_ultra": 300, "cs2_1440p_ultra": 210, "cs2_4k_ultra": 104,
            "minecraft_1080p_ultra": 380, "minecraft_1440p_ultra": 272, "minecraft_4k_ultra": 146,
            "fc27_1080p_ultra": 100, "fc27_1440p_ultra": 70, "fc27_4k_ultra": 34,
            "f1_25_1080p_ultra": 118, "f1_25_1440p_ultra": 86, "f1_25_4k_ultra": 46,
            "cod_warzone_1440p_high": 94,
            "valorant_1080p_ultra": 400, "valorant_1440p_ultra": 310, "valorant_4k_ultra": 170,
            "gta5_1080p_ultra": 100, "gta5_1440p_ultra": 80, "gta5_4k_ultra": 46,
            "dota2_1080p_ultra": 198, "dota2_1440p_ultra": 158, "dota2_4k_ultra": 92,
            "rdr2_1080p_ultra": 90, "rdr2_1440p_ultra": 66, "rdr2_4k_ultra": 34,
        }
    },
    "gtx-1660-super": {
        "gaming": {
            "cs2_1080p_ultra": 220, "cs2_1440p_ultra": 148, "cs2_4k_ultra": 68,
            "minecraft_1080p_ultra": 300, "minecraft_1440p_ultra": 210, "minecraft_4k_ultra": 110,
            "fc27_1080p_ultra": 70, "fc27_1440p_ultra": 46, "fc27_4k_ultra": 20,
            "f1_25_1080p_ultra": 88, "f1_25_1440p_ultra": 62, "f1_25_4k_ultra": 30,
            "cod_warzone_1440p_high": 70,
            "valorant_1080p_ultra": 300, "valorant_1440p_ultra": 225, "valorant_4k_ultra": 118,
            "gta5_1080p_ultra": 72, "gta5_1440p_ultra": 54, "gta5_4k_ultra": 30,
            "dota2_1080p_ultra": 142, "dota2_1440p_ultra": 108, "dota2_4k_ultra": 60,
            "rdr2_1080p_ultra": 64, "rdr2_1440p_ultra": 44, "rdr2_4k_ultra": 22,
        }
    },
    "gt-1030": {
        "gaming": {
            "cs2_1080p_ultra": 60, "cs2_1440p_ultra": 38, "cs2_4k_ultra": 16,
            "minecraft_1080p_ultra": 96, "minecraft_1440p_ultra": 62, "minecraft_4k_ultra": 30,
            "fc27_1080p_ultra": 18, "fc27_1440p_ultra": 12, "fc27_4k_ultra": 6,
            "f1_25_1080p_ultra": 26, "f1_25_1440p_ultra": 18, "f1_25_4k_ultra": 10,
            "cod_warzone_1440p_high": 18,
            "valorant_1080p_ultra": 80, "valorant_1440p_ultra": 52, "valorant_4k_ultra": 24,
            "gta5_1080p_ultra": 20, "gta5_1440p_ultra": 14, "gta5_4k_ultra": 6,
            "dota2_1080p_ultra": 42, "dota2_1440p_ultra": 28, "dota2_4k_ultra": 14,
            "rdr2_1080p_ultra": 16, "rdr2_1440p_ultra": 10, "rdr2_4k_ultra": 4,
        }
    },
    "titan-rtx": {
        "gaming": {
            "cs2_1080p_ultra": 380, "cs2_1440p_ultra": 280, "cs2_4k_ultra": 148,
            "minecraft_1080p_ultra": 460, "minecraft_1440p_ultra": 340, "minecraft_4k_ultra": 188,
            "fc27_1080p_ultra": 136, "fc27_1440p_ultra": 98, "fc27_4k_ultra": 50,
            "f1_25_1080p_ultra": 154, "f1_25_1440p_ultra": 114, "f1_25_4k_ultra": 62,
            "cod_warzone_1440p_high": 128,
            "valorant_1080p_ultra": 510, "valorant_1440p_ultra": 400, "valorant_4k_ultra": 230,
            "gta5_1080p_ultra": 128, "gta5_1440p_ultra": 106, "gta5_4k_ultra": 64,
            "dota2_1080p_ultra": 252, "dota2_1440p_ultra": 204, "dota2_4k_ultra": 124,
            "rdr2_1080p_ultra": 116, "rdr2_1440p_ultra": 90, "rdr2_4k_ultra": 50,
        }
    },

    # ===================== AMD =====================
    "rx-9070-xt": {
        "gaming": {
            "cs2_1080p_ultra": 540, "cs2_1440p_ultra": 420, "cs2_4k_ultra": 245,
            "minecraft_1080p_ultra": 620, "minecraft_1440p_ultra": 470, "minecraft_4k_ultra": 280,
            "fc27_1080p_ultra": 212, "fc27_1440p_ultra": 160, "fc27_4k_ultra": 90,
            "f1_25_1080p_ultra": 232, "f1_25_1440p_ultra": 178, "f1_25_4k_ultra": 102,
            "cod_warzone_1440p_high": 198,
            "valorant_1080p_ultra": 720, "valorant_1440p_ultra": 600, "valorant_4k_ultra": 375,
            "gta5_1080p_ultra": 186, "gta5_1440p_ultra": 160, "gta5_4k_ultra": 106,
            "dota2_1080p_ultra": 360, "dota2_1440p_ultra": 302, "dota2_4k_ultra": 198,
            "rdr2_1080p_ultra": 176, "rdr2_1440p_ultra": 144, "rdr2_4k_ultra": 86,
        }
    },
    "rx-9070": {
        "gaming": {
            "cs2_1080p_ultra": 480, "cs2_1440p_ultra": 360, "cs2_4k_ultra": 205,
            "minecraft_1080p_ultra": 560, "minecraft_1440p_ultra": 424, "minecraft_4k_ultra": 246,
            "fc27_1080p_ultra": 188, "fc27_1440p_ultra": 140, "fc27_4k_ultra": 76,
            "f1_25_1080p_ultra": 206, "f1_25_1440p_ultra": 158, "f1_25_4k_ultra": 88,
            "cod_warzone_1440p_high": 174,
            "valorant_1080p_ultra": 645, "valorant_1440p_ultra": 530, "valorant_4k_ultra": 320,
            "gta5_1080p_ultra": 166, "gta5_1440p_ultra": 142, "gta5_4k_ultra": 90,
            "dota2_1080p_ultra": 322, "dota2_1440p_ultra": 268, "dota2_4k_ultra": 170,
            "rdr2_1080p_ultra": 156, "rdr2_1440p_ultra": 126, "rdr2_4k_ultra": 72,
        }
    },
    "rx-9060-xt-16": {
        "gaming": {
            "cs2_1080p_ultra": 400, "cs2_1440p_ultra": 300, "cs2_4k_ultra": 160,
            "minecraft_1080p_ultra": 480, "minecraft_1440p_ultra": 360, "minecraft_4k_ultra": 200,
            "fc27_1080p_ultra": 146, "fc27_1440p_ultra": 106, "fc27_4k_ultra": 54,
            "f1_25_1080p_ultra": 164, "f1_25_1440p_ultra": 124, "f1_25_4k_ultra": 68,
            "cod_warzone_1440p_high": 132,
            "valorant_1080p_ultra": 540, "valorant_1440p_ultra": 430, "valorant_4k_ultra": 250,
            "gta5_1080p_ultra": 138, "gta5_1440p_ultra": 114, "gta5_4k_ultra": 70,
            "dota2_1080p_270": 0, "dota2_1080p_ultra": 270, "dota2_1440p_ultra": 220, "dota2_4k_ultra": 136,
            "rdr2_1080p_ultra": 126, "rdr2_1440p_ultra": 98, "rdr2_4k_ultra": 54,
        }
    },
    "rx-7900-xtx": {
        "gaming": {
            "cs2_1080p_ultra": 560, "cs2_1440p_ultra": 440, "cs2_4k_ultra": 262,
            "minecraft_1080p_ultra": 640, "minecraft_1440p_ultra": 490, "minecraft_4k_ultra": 294,
            "fc27_1080p_ultra": 222, "fc27_1440p_ultra": 168, "fc27_4k_ultra": 96,
            "f1_25_1080p_ultra": 242, "f1_25_1440p_ultra": 188, "f1_25_4k_ultra": 108,
            "cod_warzone_1440p_high": 206,
            "valorant_1080p_ultra": 750, "valorant_1440p_ultra": 630, "valorant_4k_ultra": 395,
            "gta5_1080p_ultra": 194, "gta5_1440p_ultra": 166, "gta5_4k_ultra": 110,
            "dota2_1080p_ultra": 374, "dota2_1440p_ultra": 314, "dota2_4k_ultra": 206,
            "rdr2_1080p_ultra": 184, "rdr2_1440p_ultra": 150, "rdr2_4k_ultra": 90,
        }
    },
    "rx-7900-xt": {
        "gaming": {
            "cs2_1080p_ultra": 520, "cs2_1440p_ultra": 400, "cs2_4k_ultra": 230,
            "minecraft_1080p_ultra": 600, "minecraft_1440p_ultra": 460, "minecraft_4k_ultra": 270,
            "fc27_1080p_ultra": 200, "fc27_1440p_ultra": 152, "fc27_4k_ultra": 84,
            "f1_25_1080p_ultra": 220, "f1_25_1440p_ultra": 170, "f1_25_4k_ultra": 98,
            "cod_warzone_1440p_high": 188,
            "valorant_1080p_ultra": 700, "valorant_1440p_ultra": 580, "valorant_4k_ultra": 360,
            "gta5_1080p_ultra": 180, "gta5_1440p_ultra": 154, "gta5_4k_ultra": 102,
            "dota2_1080p_ultra": 350, "dota2_1440p_ultra": 296, "dota2_4k_ultra": 192,
            "rdr2_1080p_ultra": 170, "rdr2_1440p_ultra": 138, "rdr2_4k_ultra": 82,
        }
    },
    "rx-7800-xt": {
        "gaming": {
            "cs2_1080p_ultra": 430, "cs2_1440p_ultra": 320, "cs2_4k_ultra": 175,
            "minecraft_1080p_ultra": 510, "minecraft_1440p_ultra": 380, "minecraft_4k_ultra": 215,
            "fc27_1080p_ultra": 160, "fc27_1440p_ultra": 118, "fc27_4k_ultra": 62,
            "f1_25_1080p_ultra": 178, "f1_25_1440p_ultra": 134, "f1_25_4k_ultra": 74,
            "cod_warzone_1440p_high": 152,
            "valorant_1080p_ultra": 580, "valorant_1440p_ultra": 460, "valorant_4k_ultra": 275,
            "gta5_1080p_ultra": 148, "gta5_1440p_ultra": 124, "gta5_4k_ultra": 78,
            "dota2_1080p_ultra": 290, "dota2_1440p_ultra": 238, "dota2_4k_ultra": 150,
            "rdr2_1080p_ultra": 136, "rdr2_1440p_ultra": 108, "rdr2_4k_ultra": 62,
        }
    },
    "rx-7700-xt": {
        "gaming": {
            "cs2_1080p_ultra": 400, "cs2_1440p_ultra": 300, "cs2_4k_ultra": 160,
            "minecraft_1080p_ultra": 480, "minecraft_1440p_ultra": 360, "minecraft_4k_ultra": 200,
            "fc27_1080p_ultra": 146, "fc27_1440p_ultra": 106, "fc27_4k_ultra": 54,
            "f1_25_1080p_ultra": 164, "f1_25_1440p_ultra": 124, "f1_25_4k_ultra": 68,
            "cod_warzone_1440p_high": 134,
            "valorant_1080p_ultra": 540, "valorant_1440p_ultra": 430, "valorant_4k_ultra": 250,
            "gta5_1080p_ultra": 138, "gta5_1440p_ultra": 114, "gta5_4k_ultra": 70,
            "dota2_1080p_ultra": 270, "dota2_1440p_ultra": 220, "dota2_4k_ultra": 136,
            "rdr2_1080p_ultra": 126, "rdr2_1440p_ultra": 98, "rdr2_4k_ultra": 54,
        }
    },
    "rx-7600-xt": {
        "gaming": {
            "cs2_1080p_ultra": 340, "cs2_1440p_ultra": 245, "cs2_4k_ultra": 125,
            "minecraft_1080p_ultra": 410, "minecraft_1440p_ultra": 300, "minecraft_4k_ultra": 165,
            "fc27_1080p_ultra": 114, "fc27_1440p_ultra": 82, "fc27_4k_ultra": 40,
            "f1_25_1080p_ultra": 130, "f1_25_1440p_ultra": 96, "f1_25_4k_ultra": 52,
            "cod_warzone_1440p_high": 112,
            "valorant_1080p_ultra": 455, "valorant_1440p_ultra": 350, "valorant_4k_ultra": 195,
            "gta5_1080p_ultra": 114, "gta5_1440p_ultra": 92, "gta5_4k_ultra": 54,
            "dota2_1080p_ultra": 224, "dota2_1440p_ultra": 180, "dota2_4k_ultra": 106,
            "rdr2_1080p_ultra": 102, "rdr2_1440p_ultra": 78, "rdr2_4k_ultra": 42,
        }
    },
    "rx-7600": {
        "gaming": {
            "cs2_1080p_ultra": 320, "cs2_1440p_ultra": 230, "cs2_4k_ultra": 116,
            "minecraft_1080p_ultra": 400, "minecraft_1440p_ultra": 292, "minecraft_4k_ultra": 158,
            "fc27_1080p_ultra": 108, "fc27_1440p_ultra": 78, "fc27_4k_ultra": 38,
            "f1_25_1080p_ultra": 126, "f1_25_1440p_ultra": 94, "f1_25_4k_ultra": 50,
            "cod_warzone_1440p_high": 102,
            "valorant_1080p_ultra": 430, "valorant_1440p_ultra": 330, "valorant_4k_ultra": 185,
            "gta5_1080p_ultra": 108, "gta5_1440p_ultra": 86, "gta5_4k_ultra": 50,
            "dota2_1080p_ultra": 212, "dota2_1440p_ultra": 168, "dota2_4k_ultra": 100,
            "rdr2_1080p_ultra": 96, "rdr2_1440p_ultra": 72, "rdr2_4k_ultra": 38,
        }
    },
    "rx-6950-xt": {
        "gaming": {
            "cs2_1080p_ultra": 460, "cs2_1440p_ultra": 350, "cs2_4k_ultra": 195,
            "minecraft_1080p_ultra": 540, "minecraft_1440p_ultra": 410, "minecraft_4k_ultra": 235,
            "fc27_1080p_ultra": 172, "fc27_1440p_ultra": 128, "fc27_4k_ultra": 68,
            "f1_25_1080p_ultra": 192, "f1_25_1440p_ultra": 146, "f1_25_4k_ultra": 82,
            "cod_warzone_1440p_high": 162,
            "valorant_1080p_ultra": 620, "valorant_1440p_ultra": 500, "valorant_4k_ultra": 300,
            "gta5_1080p_ultra": 158, "gta5_1440p_ultra": 132, "gta5_4k_ultra": 84,
            "dota2_1080p_ultra": 310, "dota2_1440p_ultra": 256, "dota2_4k_ultra": 162,
            "rdr2_1080p_ultra": 146, "rdr2_1440p_ultra": 118, "rdr2_4k_ultra": 68,
        }
    },
    "rx-6800-xt": {
        "gaming": {
            "cs2_1080p_ultra": 430, "cs2_1440p_ultra": 320, "cs2_4k_ultra": 175,
            "minecraft_1080p_ultra": 510, "minecraft_1440p_ultra": 380, "minecraft_4k_ultra": 215,
            "fc27_1080p_ultra": 160, "fc27_1440p_ultra": 118, "fc27_4k_ultra": 62,
            "f1_25_1080p_ultra": 178, "f1_25_1440p_ultra": 134, "f1_25_4k_ultra": 74,
            "cod_warzone_1440p_high": 148,
            "valorant_1080p_ultra": 580, "valorant_1440p_ultra": 460, "valorant_4k_ultra": 275,
            "gta5_1080p_ultra": 148, "gta5_1440p_ultra": 124, "gta5_4k_ultra": 78,
            "dota2_1080p_ultra": 290, "dota2_1440p_ultra": 238, "dota2_4k_ultra": 150,
            "rdr2_1080p_ultra": 136, "rdr2_1440p_ultra": 108, "rdr2_4k_ultra": 62,
        }
    },
    "rx-6700-xt": {
        "gaming": {
            "cs2_1080p_ultra": 340, "cs2_1440p_ultra": 245, "cs2_4k_ultra": 125,
            "minecraft_1080p_ultra": 410, "minecraft_1440p_ultra": 300, "minecraft_4k_ultra": 165,
            "fc27_1080p_ultra": 114, "fc27_1440p_ultra": 82, "fc27_4k_ultra": 40,
            "f1_25_1080p_ultra": 130, "f1_25_1440p_ultra": 96, "f1_25_4k_ultra": 52,
            "cod_warzone_1440p_high": 112,
            "valorant_1080p_ultra": 455, "valorant_1440p_ultra": 350, "valorant_4k_ultra": 195,
            "gta5_1080p_ultra": 114, "gta5_1440p_ultra": 92, "gta5_4k_ultra": 54,
            "dota2_1080p_ultra": 224, "dota2_1440p_ultra": 180, "dota2_4k_ultra": 106,
            "rdr2_1080p_ultra": 102, "rdr2_1440p_ultra": 78, "rdr2_4k_ultra": 42,
        }
    },
    "rx-6600": {
        "gaming": {
            "cs2_1080p_ultra": 260, "cs2_1440p_ultra": 180, "cs2_4k_ultra": 88,
            "minecraft_1080p_ultra": 340, "minecraft_1440p_ultra": 240, "minecraft_4k_ultra": 130,
            "fc27_1080p_ultra": 86, "fc27_1440p_ultra": 60, "fc27_4k_ultra": 26,
            "f1_25_1080p_ultra": 102, "f1_25_1440p_ultra": 74, "f1_25_4k_ultra": 38,
            "cod_warzone_1440p_high": 90,
            "valorant_1080p_ultra": 350, "valorant_1440p_ultra": 260, "valorant_4k_ultra": 140,
            "gta5_1080p_ultra": 86, "gta5_1440p_ultra": 66, "gta5_4k_ultra": 36,
            "dota2_1080p_ultra": 168, "dota2_1440p_ultra": 132, "dota2_4k_ultra": 74,
            "rdr2_1080p_ultra": 78, "rdr2_1440p_ultra": 56, "rdr2_4k_ultra": 28,
        }
    },
    "rx-5700-xt": {
        "gaming": {
            "cs2_1080p_ultra": 270, "cs2_1440p_ultra": 190, "cs2_4k_ultra": 92,
            "minecraft_1080p_ultra": 350, "minecraft_1440p_ultra": 250, "minecraft_4k_ultra": 135,
            "fc27_1080p_ultra": 90, "fc27_1440p_ultra": 62, "fc27_4k_ultra": 28,
            "f1_25_1080p_ultra": 106, "f1_25_1440p_ultra": 78, "f1_25_4k_ultra": 40,
            "cod_warzone_1440p_high": 96,
            "valorant_1080p_ultra": 360, "valorant_1440p_ultra": 270, "valorant_4k_ultra": 146,
            "gta5_1080p_ultra": 90, "gta5_1440p_ultra": 70, "gta5_4k_ultra": 38,
            "dota2_1080p_ultra": 174, "dota2_1440p_ultra": 138, "dota2_4k_ultra": 78,
            "rdr2_1080p_ultra": 82, "rdr2_1440p_ultra": 58, "rdr2_4k_ultra": 30,
        }
    },
    "rx-580": {
        "gaming": {
            "cs2_1080p_ultra": 160, "cs2_1440p_ultra": 104, "cs2_4k_ultra": 48,
            "minecraft_1080p_ultra": 230, "minecraft_1440p_ultra": 160, "minecraft_4k_ultra": 84,
            "fc27_1080p_ultra": 50, "fc27_1440p_ultra": 32, "fc27_4k_ultra": 14,
            "f1_25_1080p_ultra": 64, "f1_25_1440p_ultra": 44, "f1_25_4k_ultra": 20,
            "cod_warzone_1440p_high": 58,
            "valorant_1080p_ultra": 210, "valorant_1440p_ultra": 150, "valorant_4k_ultra": 76,
            "gta5_1080p_ultra": 52, "gta5_1440p_ultra": 38, "gta5_4k_ultra": 20,
            "dota2_1080p_ultra": 100, "dota2_1440p_ultra": 74, "dota2_4k_ultra": 40,
            "rdr2_1080p_ultra": 44, "rdr2_1440p_ultra": 30, "rdr2_4k_ultra": 14,
        }
    },
    "radeon-vii": {
        "gaming": {
            "cs2_1080p_ultra": 320, "cs2_1440p_ultra": 230, "cs2_4k_ultra": 116,
            "minecraft_1080p_ultra": 400, "minecraft_1440p_ultra": 292, "minecraft_4k_ultra": 158,
            "fc27_1080p_ultra": 110, "fc27_1440p_ultra": 78, "fc27_4k_ultra": 38,
            "f1_25_1080p_ultra": 128, "f1_25_1440p_ultra": 94, "f1_25_4k_ultra": 50,
            "cod_warzone_1440p_high": 102,
            "valorant_1080p_ultra": 430, "valorant_1440p_ultra": 330, "valorant_4k_ultra": 185,
            "gta5_1080p_ultra": 108, "gta5_1440p_ultra": 86, "gta5_4k_ultra": 50,
            "dota2_1080p_ultra": 212, "dota2_1440p_ultra": 168, "dota2_4k_ultra": 100,
            "rdr2_1080p_ultra": 96, "rdr2_1440p_ultra": 72, "rdr2_4k_ultra": 38,
        }
    },

    # ===================== Intel =====================
    "arc-b580": {
        "gaming": {
            "cs2_1080p_ultra": 360, "cs2_1440p_ultra": 260, "cs2_4k_ultra": 135,
            "minecraft_1080p_ultra": 430, "minecraft_1440p_ultra": 320, "minecraft_4k_ultra": 175,
            "fc27_1080p_ultra": 122, "fc27_1440p_ultra": 88, "fc27_4k_ultra": 44,
            "f1_25_1080p_ultra": 140, "f1_25_1440p_ultra": 104, "f1_25_4k_ultra": 56,
            "cod_warzone_1440p_high": 116,
            "valorant_1080p_ultra": 480, "valorant_1440p_ultra": 375, "valorant_4k_ultra": 210,
            "gta5_1080p_ultra": 120, "gta5_1440p_ultra": 98, "gta5_4k_ultra": 58,
            "dota2_1080p_ultra": 236, "dota2_1440p_ultra": 190, "dota2_4k_ultra": 112,
            "rdr2_1080p_ultra": 108, "rdr2_1440p_ultra": 82, "rdr2_4k_ultra": 44,
        }
    },
    "arc-b570": {
        "gaming": {
            "cs2_1080p_ultra": 300, "cs2_1440p_ultra": 210, "cs2_4k_ultra": 108,
            "minecraft_1080p_ultra": 370, "minecraft_1440p_ultra": 270, "minecraft_4k_ultra": 145,
            "fc27_1080p_ultra": 100, "fc27_1440p_ultra": 70, "fc27_4k_ultra": 34,
            "f1_25_1080p_ultra": 118, "f1_25_1440p_ultra": 86, "f1_25_4k_ultra": 46,
            "cod_warzone_1440p_high": 102,
            "valorant_1080p_ultra": 410, "valorant_1440p_ultra": 320, "valorant_4k_ultra": 180,
            "gta5_1080p_ultra": 102, "gta5_1440p_ultra": 82, "gta5_4k_ultra": 48,
            "dota2_1080p_ultra": 200, "dota2_1440p_ultra": 162, "dota2_4k_ultra": 96,
            "rdr2_1080p_ultra": 92, "rdr2_1440p_ultra": 68, "rdr2_4k_ultra": 36,
        }
    },
    "arc-a770": {
        "gaming": {
            "cs2_1080p_ultra": 320, "cs2_1440p_ultra": 230, "cs2_4k_ultra": 116,
            "minecraft_1080p_ultra": 390, "minecraft_1440p_ultra": 280, "minecraft_4k_ultra": 152,
            "fc27_1080p_ultra": 106, "fc27_1440p_ultra": 76, "fc27_4k_ultra": 36,
            "f1_25_1080p_ultra": 124, "f1_25_1440p_ultra": 90, "f1_25_4k_ultra": 48,
            "cod_warzone_1440p_high": 106,
            "valorant_1080p_ultra": 430, "valorant_1440p_ultra": 330, "valorant_4k_ultra": 185,
            "gta5_1080p_ultra": 108, "gta5_1440p_ultra": 86, "gta5_4k_ultra": 50,
            "dota2_1080p_ultra": 212, "dota2_1440p_ultra": 168, "dota2_4k_ultra": 100,
            "rdr2_1080p_ultra": 96, "rdr2_1440p_ultra": 72, "rdr2_4k_ultra": 38,
        }
    },
    "arc-a580": {
        "gaming": {
            "cs2_1080p_ultra": 280, "cs2_1440p_ultra": 195, "cs2_4k_ultra": 98,
            "minecraft_1080p_ultra": 350, "minecraft_1440p_ultra": 250, "minecraft_4k_ultra": 135,
            "fc27_1080p_ultra": 92, "fc27_1440p_ultra": 66, "fc27_4k_ultra": 30,
            "f1_25_1080p_ultra": 108, "f1_25_1440p_ultra": 78, "f1_25_4k_ultra": 40,
            "cod_warzone_1440p_high": 94,
            "valorant_1080p_ultra": 380, "valorant_1440p_ultra": 290, "valorant_4k_ultra": 160,
            "gta5_1080p_ultra": 96, "gta5_1440p_ultra": 74, "gta5_4k_ultra": 42,
            "dota2_1080p_ultra": 186, "dota2_1440p_ultra": 146, "dota2_4k_ultra": 86,
            "rdr2_1080p_ultra": 84, "rdr2_1440p_ultra": 62, "rdr2_4k_ultra": 32,
        }
    },
    "arc-a380": {
        "gaming": {
            "cs2_1080p_ultra": 170, "cs2_1440p_ultra": 112, "cs2_4k_ultra": 52,
            "minecraft_1080p_ultra": 240, "minecraft_1440p_ultra": 168, "minecraft_4k_ultra": 88,
            "fc27_1080p_ultra": 54, "fc27_1440p_ultra": 36, "fc27_4k_ultra": 16,
            "f1_25_1080p_ultra": 68, "f1_25_1440p_ultra": 48, "f1_25_4k_ultra": 22,
            "cod_warzone_1440p_high": 62,
            "valorant_1080p_ultra": 225, "valorant_1440p_ultra": 162, "valorant_4k_ultra": 82,
            "gta5_1080p_ultra": 56, "gta5_1440p_ultra": 42, "gta5_4k_ultra": 22,
            "dota2_1080p_ultra": 108, "dota2_1440p_ultra": 80, "dota2_4k_ultra": 44,
            "rdr2_1080p_ultra": 48, "rdr2_1440p_ultra": 32, "rdr2_4k_ultra": 16,
        }
    },
    "arc-pro-b60": {
        "gaming": {
            "cs2_1080p_ultra": 370, "cs2_1440p_ultra": 268, "cs2_4k_ultra": 140,
            "minecraft_1080p_ultra": 440, "minecraft_1440p_ultra": 328, "minecraft_4k_ultra": 180,
            "fc27_1080p_ultra": 125, "fc27_1440p_ultra": 90, "fc27_4k_ultra": 45,
            "f1_25_1080p_ultra": 144, "f1_25_1440p_ultra": 107, "f1_25_4k_ultra": 58,
            "cod_warzone_1440p_high": 118,
            "valorant_1080p_ultra": 495, "valorant_1440p_ultra": 388, "valorant_4k_ultra": 218,
            "gta5_1080p_ultra": 124, "gta5_1440p_ultra": 102, "gta5_4k_ultra": 60,
            "dota2_1080p_ultra": 244, "dota2_1440p_ultra": 196, "dota2_4k_ultra": 116,
            "rdr2_1080p_ultra": 112, "rdr2_1440p_ultra": 86, "rdr2_4k_ultra": 46,
        }
    },
    "arc-pro-a60": {
        "gaming": {
            "cs2_1080p_ultra": 300, "cs2_1440p_ultra": 210, "cs2_4k_ultra": 108,
            "minecraft_1080p_ultra": 370, "minecraft_1440p_ultra": 270, "minecraft_4k_ultra": 145,
            "fc27_1080p_ultra": 100, "fc27_1440p_ultra": 70, "fc27_4k_ultra": 34,
            "f1_25_1080p_ultra": 118, "f1_25_1440p_ultra": 86, "f1_25_4k_ultra": 46,
            "cod_warzone_1440p_high": 98,
            "valorant_1080p_ultra": 410, "valorant_1440p_ultra": 320, "valorant_4k_ultra": 180,
            "gta5_1080p_ultra": 102, "gta5_1440p_ultra": 82, "gta5_4k_ultra": 48,
            "dota2_1080p_ultra": 200, "dota2_1440p_ultra": 162, "dota2_4k_ultra": 96,
            "rdr2_1080p_ultra": 92, "rdr2_1440p_ultra": 68, "rdr2_4k_ultra": 36,
        }
    },
}