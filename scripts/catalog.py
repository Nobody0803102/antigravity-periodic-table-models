# -*- coding: utf-8 -*-
"""元素周期表 118 号元素与 Antigravity 模型映射目录（零外部依赖）。"""

from __future__ import annotations

from typing import Any

# 标准 18 列布局：row 1..7 为主表，row 9 为镧系（57-71），row 10 为锕系（89-103）
ELEMENTS_118: list[dict[str, Any]] = [
    # 第 1 周期
    {"z": 1, "sym": "H", "zh": "氢", "en": "Hydrogen", "row": 1, "col": 1, "group": "nonmetal"},
    {"z": 2, "sym": "He", "zh": "氦", "en": "Helium", "row": 1, "col": 18, "group": "noble"},
    # 第 2 周期
    {"z": 3, "sym": "Li", "zh": "锂", "en": "Lithium", "row": 2, "col": 1, "group": "alkali"},
    {"z": 4, "sym": "Be", "zh": "铍", "en": "Beryllium", "row": 2, "col": 2, "group": "alkaline"},
    {"z": 5, "sym": "B", "zh": "硼", "en": "Boron", "row": 2, "col": 13, "group": "metalloid"},
    {"z": 6, "sym": "C", "zh": "碳", "en": "Carbon", "row": 2, "col": 14, "group": "nonmetal"},
    {"z": 7, "sym": "N", "zh": "氮", "en": "Nitrogen", "row": 2, "col": 15, "group": "nonmetal"},
    {"z": 8, "sym": "O", "zh": "氧", "en": "Oxygen", "row": 2, "col": 16, "group": "nonmetal"},
    {"z": 9, "sym": "F", "zh": "氟", "en": "Fluorine", "row": 2, "col": 17, "group": "halogen"},
    {"z": 10, "sym": "Ne", "zh": "氖", "en": "Neon", "row": 2, "col": 18, "group": "noble"},
    # 第 3 周期
    {"z": 11, "sym": "Na", "zh": "钠", "en": "Sodium", "row": 3, "col": 1, "group": "alkali"},
    {"z": 12, "sym": "Mg", "zh": "镁", "en": "Magnesium", "row": 3, "col": 2, "group": "alkaline"},
    {"z": 13, "sym": "Al", "zh": "铝", "en": "Aluminium", "row": 3, "col": 13, "group": "post-transition"},
    {"z": 14, "sym": "Si", "zh": "硅", "en": "Silicon", "row": 3, "col": 14, "group": "metalloid"},
    {"z": 15, "sym": "P", "zh": "磷", "en": "Phosphorus", "row": 3, "col": 15, "group": "nonmetal"},
    {"z": 16, "sym": "S", "zh": "硫", "en": "Sulfur", "row": 3, "col": 16, "group": "nonmetal"},
    {"z": 17, "sym": "Cl", "zh": "氯", "en": "Chlorine", "row": 3, "col": 17, "group": "halogen"},
    {"z": 18, "sym": "Ar", "zh": "氩", "en": "Argon", "row": 3, "col": 18, "group": "noble"},
    # 第 4 周期
    {"z": 19, "sym": "K", "zh": "钾", "en": "Potassium", "row": 4, "col": 1, "group": "alkali"},
    {"z": 20, "sym": "Ca", "zh": "钙", "en": "Calcium", "row": 4, "col": 2, "group": "alkaline"},
    {"z": 21, "sym": "Sc", "zh": "钪", "en": "Scandium", "row": 4, "col": 3, "group": "transition"},
    {"z": 22, "sym": "Ti", "zh": "钛", "en": "Titanium", "row": 4, "col": 4, "group": "transition"},
    {"z": 23, "sym": "V", "zh": "钒", "en": "Vanadium", "row": 4, "col": 5, "group": "transition"},
    {"z": 24, "sym": "Cr", "zh": "铬", "en": "Chromium", "row": 4, "col": 6, "group": "transition"},
    {"z": 25, "sym": "Mn", "zh": "锰", "en": "Manganese", "row": 4, "col": 7, "group": "transition"},
    {"z": 26, "sym": "Fe", "zh": "铁", "en": "Iron", "row": 4, "col": 8, "group": "transition"},
    {"z": 27, "sym": "Co", "zh": "钴", "en": "Cobalt", "row": 4, "col": 9, "group": "transition"},
    {"z": 28, "sym": "Ni", "zh": "镍", "en": "Nickel", "row": 4, "col": 10, "group": "transition"},
    {"z": 29, "sym": "Cu", "zh": "铜", "en": "Copper", "row": 4, "col": 11, "group": "transition"},
    {"z": 30, "sym": "Zn", "zh": "锌", "en": "Zinc", "row": 4, "col": 12, "group": "transition"},
    {"z": 31, "sym": "Ga", "zh": "镓", "en": "Gallium", "row": 4, "col": 13, "group": "post-transition"},
    {"z": 32, "sym": "Ge", "zh": "锗", "en": "Germanium", "row": 4, "col": 14, "group": "metalloid"},
    {"z": 33, "sym": "As", "zh": "砷", "en": "Arsenic", "row": 4, "col": 15, "group": "metalloid"},
    {"z": 34, "sym": "Se", "zh": "硒", "en": "Selenium", "row": 4, "col": 16, "group": "nonmetal"},
    {"z": 35, "sym": "Br", "zh": "溴", "en": "Bromine", "row": 4, "col": 17, "group": "halogen"},
    {"z": 36, "sym": "Kr", "zh": "氪", "en": "Krypton", "row": 4, "col": 18, "group": "noble"},
    # 第 5 周期
    {"z": 37, "sym": "Rb", "zh": "铷", "en": "Rubidium", "row": 5, "col": 1, "group": "alkali"},
    {"z": 38, "sym": "Sr", "zh": "锶", "en": "Strontium", "row": 5, "col": 2, "group": "alkaline"},
    {"z": 39, "sym": "Y", "zh": "钇", "en": "Yttrium", "row": 5, "col": 3, "group": "transition"},
    {"z": 40, "sym": "Zr", "zh": "锆", "en": "Zirconium", "row": 5, "col": 4, "group": "transition"},
    {"z": 41, "sym": "Nb", "zh": "铌", "en": "Niobium", "row": 5, "col": 5, "group": "transition"},
    {"z": 42, "sym": "Mo", "zh": "钼", "en": "Molybdenum", "row": 5, "col": 6, "group": "transition"},
    {"z": 43, "sym": "Tc", "zh": "锝", "en": "Technetium", "row": 5, "col": 7, "group": "transition"},
    {"z": 44, "sym": "Ru", "zh": "钌", "en": "Ruthenium", "row": 5, "col": 8, "group": "transition"},
    {"z": 45, "sym": "Rh", "zh": "铑", "en": "Rhodium", "row": 5, "col": 9, "group": "transition"},
    {"z": 46, "sym": "Pd", "zh": "钯", "en": "Palladium", "row": 5, "col": 10, "group": "transition"},
    {"z": 47, "sym": "Ag", "zh": "银", "en": "Silver", "row": 5, "col": 11, "group": "transition"},
    {"z": 48, "sym": "Cd", "zh": "镉", "en": "Cadmium", "row": 5, "col": 12, "group": "transition"},
    {"z": 49, "sym": "In", "zh": "铟", "en": "Indium", "row": 5, "col": 13, "group": "post-transition"},
    {"z": 50, "sym": "Sn", "zh": "锡", "en": "Tin", "row": 5, "col": 14, "group": "post-transition"},
    {"z": 51, "sym": "Sb", "zh": "锑", "en": "Antimony", "row": 5, "col": 15, "group": "metalloid"},
    {"z": 52, "sym": "Te", "zh": "碲", "en": "Tellurium", "row": 5, "col": 16, "group": "metalloid"},
    {"z": 53, "sym": "I", "zh": "碘", "en": "Iodine", "row": 5, "col": 17, "group": "halogen"},
    {"z": 54, "sym": "Xe", "zh": "氙", "en": "Xenon", "row": 5, "col": 18, "group": "noble"},
    # 第 6 周期（57-71 在下方镧系第 9 行）
    {"z": 55, "sym": "Cs", "zh": "铯", "en": "Caesium", "row": 6, "col": 1, "group": "alkali"},
    {"z": 56, "sym": "Ba", "zh": "钡", "en": "Barium", "row": 6, "col": 2, "group": "alkaline"},
    {"z": 72, "sym": "Hf", "zh": "铪", "en": "Hafnium", "row": 6, "col": 4, "group": "transition"},
    {"z": 73, "sym": "Ta", "zh": "钽", "en": "Tantalum", "row": 6, "col": 5, "group": "transition"},
    {"z": 74, "sym": "W", "zh": "钨", "en": "Tungsten", "row": 6, "col": 6, "group": "transition"},
    {"z": 75, "sym": "Re", "zh": "铼", "en": "Rhenium", "row": 6, "col": 7, "group": "transition"},
    {"z": 76, "sym": "Os", "zh": "锇", "en": "Osmium", "row": 6, "col": 8, "group": "transition"},
    {"z": 77, "sym": "Ir", "zh": "铱", "en": "Iridium", "row": 6, "col": 9, "group": "transition"},
    {"z": 78, "sym": "Pt", "zh": "铂", "en": "Platinum", "row": 6, "col": 10, "group": "transition"},
    {"z": 79, "sym": "Au", "zh": "金", "en": "Gold", "row": 6, "col": 11, "group": "transition"},
    {"z": 80, "sym": "Hg", "zh": "汞", "en": "Mercury", "row": 6, "col": 12, "group": "transition"},
    {"z": 81, "sym": "Tl", "zh": "铊", "en": "Thallium", "row": 6, "col": 13, "group": "post-transition"},
    {"z": 82, "sym": "Pb", "zh": "铅", "en": "Lead", "row": 6, "col": 14, "group": "post-transition"},
    {"z": 83, "sym": "Bi", "zh": "铋", "en": "Bismuth", "row": 6, "col": 15, "group": "post-transition"},
    {"z": 84, "sym": "Po", "zh": "钋", "en": "Polonium", "row": 6, "col": 16, "group": "post-transition"},
    {"z": 85, "sym": "At", "zh": "砹", "en": "Astatine", "row": 6, "col": 17, "group": "halogen"},
    {"z": 86, "sym": "Rn", "zh": "氡", "en": "Radon", "row": 6, "col": 18, "group": "noble"},
    # 第 7 周期（89-103 在下方锕系第 10 行）
    {"z": 87, "sym": "Fr", "zh": "钫", "en": "Francium", "row": 7, "col": 1, "group": "alkali"},
    {"z": 88, "sym": "Ra", "zh": "镭", "en": "Radium", "row": 7, "col": 2, "group": "alkaline"},
    {"z": 104, "sym": "Rf", "zh": "𬬻", "en": "Rutherfordium", "row": 7, "col": 4, "group": "transition"},
    {"z": 105, "sym": "Db", "zh": "𬬊", "en": "Dubnium", "row": 7, "col": 5, "group": "transition"},
    {"z": 106, "sym": "Sg", "zh": "𬭳", "en": "Seaborgium", "row": 7, "col": 6, "group": "transition"},
    {"z": 107, "sym": "Bh", "zh": "𬭛", "en": "Bohrium", "row": 7, "col": 7, "group": "transition"},
    {"z": 108, "sym": "Hs", "zh": "𬭶", "en": "Hassium", "row": 7, "col": 8, "group": "transition"},
    {"z": 109, "sym": "Mt", "zh": "鿏", "en": "Meitnerium", "row": 7, "col": 9, "group": "transition"},
    {"z": 110, "sym": "Ds", "zh": "𫟼", "en": "Darmstadtium", "row": 7, "col": 10, "group": "transition"},
    {"z": 111, "sym": "Rg", "zh": "𬬭", "en": "Roentgenium", "row": 7, "col": 11, "group": "transition"},
    {"z": 112, "sym": "Cn", "zh": "鿔", "en": "Copernicium", "row": 7, "col": 12, "group": "transition"},
    {"z": 113, "sym": "Nh", "zh": "鿭", "en": "Nihonium", "row": 7, "col": 13, "group": "post-transition"},
    {"z": 114, "sym": "Fl", "zh": "鈇", "en": "Flerovium", "row": 7, "col": 14, "group": "post-transition"},
    {"z": 115, "sym": "Mc", "zh": "镆", "en": "Moscovium", "row": 7, "col": 15, "group": "post-transition"},
    {"z": 116, "sym": "Lv", "zh": "𫟷", "en": "Livermorium", "row": 7, "col": 16, "group": "post-transition"},
    {"z": 117, "sym": "Ts", "zh": "鿬", "en": "Tennessine", "row": 7, "col": 17, "group": "halogen"},
    {"z": 118, "sym": "Og", "zh": "鿫", "en": "Oganesson", "row": 7, "col": 18, "group": "noble"},
    # 镧系（第 9 行，第 4..18 列）
    {"z": 57, "sym": "La", "zh": "镧", "en": "Lanthanum", "row": 9, "col": 4, "group": "lanthanide"},
    {"z": 58, "sym": "Ce", "zh": "铈", "en": "Cerium", "row": 9, "col": 5, "group": "lanthanide"},
    {"z": 59, "sym": "Pr", "zh": "镨", "en": "Praseodymium", "row": 9, "col": 6, "group": "lanthanide"},
    {"z": 60, "sym": "Nd", "zh": "钕", "en": "Neodymium", "row": 9, "col": 7, "group": "lanthanide"},
    {"z": 61, "sym": "Pm", "zh": "钷", "en": "Promethium", "row": 9, "col": 8, "group": "lanthanide"},
    {"z": 62, "sym": "Sm", "zh": "钐", "en": "Samarium", "row": 9, "col": 9, "group": "lanthanide"},
    {"z": 63, "sym": "Eu", "zh": "铕", "en": "Europium", "row": 9, "col": 10, "group": "lanthanide"},
    {"z": 64, "sym": "Gd", "zh": "钆", "en": "Gadolinium", "row": 9, "col": 11, "group": "lanthanide"},
    {"z": 65, "sym": "Tb", "zh": "铽", "en": "Terbium", "row": 9, "col": 12, "group": "lanthanide"},
    {"z": 66, "sym": "Dy", "zh": "镝", "en": "Dysprosium", "row": 9, "col": 13, "group": "lanthanide"},
    {"z": 67, "sym": "Ho", "zh": "钬", "en": "Holmium", "row": 9, "col": 14, "group": "lanthanide"},
    {"z": 68, "sym": "Er", "zh": "铒", "en": "Erbium", "row": 9, "col": 15, "group": "lanthanide"},
    {"z": 69, "sym": "Tm", "zh": "铥", "en": "Thulium", "row": 9, "col": 16, "group": "lanthanide"},
    {"z": 70, "sym": "Yb", "zh": "镱", "en": "Ytterbium", "row": 9, "col": 17, "group": "lanthanide"},
    {"z": 71, "sym": "Lu", "zh": "镥", "en": "Lutetium", "row": 9, "col": 18, "group": "lanthanide"},
    # 锕系（第 10 行，第 4..18 列）
    {"z": 89, "sym": "Ac", "zh": "锕", "en": "Actinium", "row": 10, "col": 4, "group": "actinide"},
    {"z": 90, "sym": "Th", "zh": "钍", "en": "Thorium", "row": 10, "col": 5, "group": "actinide"},
    {"z": 91, "sym": "Pa", "zh": "镤", "en": "Protactinium", "row": 10, "col": 6, "group": "actinide"},
    {"z": 92, "sym": "U", "zh": "铀", "en": "Uranium", "row": 10, "col": 7, "group": "actinide"},
    {"z": 93, "sym": "Np", "zh": "镎", "en": "Neptunium", "row": 10, "col": 8, "group": "actinide"},
    {"z": 94, "sym": "Pu", "zh": "钚", "en": "Plutonium", "row": 10, "col": 9, "group": "actinide"},
    {"z": 95, "sym": "Am", "zh": "镅", "en": "Americium", "row": 10, "col": 10, "group": "actinide"},
    {"z": 96, "sym": "Cm", "zh": "锔", "en": "Curium", "row": 10, "col": 11, "group": "actinide"},
    {"z": 97, "sym": "Bk", "zh": "锫", "en": "Berkelium", "row": 10, "col": 12, "group": "actinide"},
    {"z": 98, "sym": "Cf", "zh": "锎", "en": "Californium", "row": 10, "col": 13, "group": "actinide"},
    {"z": 99, "sym": "Es", "zh": "锿", "en": "Einsteinium", "row": 10, "col": 14, "group": "actinide"},
    {"z": 100, "sym": "Fm", "zh": "镄", "en": "Fermium", "row": 10, "col": 15, "group": "actinide"},
    {"z": 101, "sym": "Md", "zh": "钔", "en": "Mendelevium", "row": 10, "col": 16, "group": "actinide"},
    {"z": 102, "sym": "No", "zh": "锘", "en": "Nobelium", "row": 10, "col": 17, "group": "actinide"},
    {"z": 103, "sym": "Lr", "zh": "铹", "en": "Lawrencium", "row": 10, "col": 18, "group": "actinide"},
]

ACTIVE_MODELS: dict[str, dict[str, Any]] = {
    "H": {
        "key": "H",
        "z": 1,
        "sym": "H",
        "shortName": "Hydrogen",
        "modelName": "Gemini 4 Hydrogen",
        "color": "#38bdf8",
        "tagline": "全套餐日常主力 · 高频执行",
        "summary": "轻快敏捷的基础主力元素，适合日常对话、快速代码修改、脚本编写与多轮常规 Agent 任务。",
        "thinkingLevels": ["Low", "Medium", "High", "XHigh"],
        "defaultLevel": "Medium",
        "thinkingNote": "默认 Medium 档兼顾速度与智商；简单问答可切 Low。",
        "subagentModelTemplate": "Gemini Hydrogen ({level})",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-4-hydrogen-{level}",
        "conversationModel": "gemini-4-hydrogen-medium",
        "fallbackAlias": "flash",
        "contextWindow": "1M",
        "speed": "极快",
        "costTier": "低",
        "priceHint": "经济主力档（全套餐可用）",
        "planHint": "所有套餐可用（默认高速执行位已由 2 He 接棒，仍可正常使用）",
        "bestFor": ["日常问答与文案润色", "轻量代码修改与测试", "常规多轮执行循环"],
        "tags": ["daily", "fast", "coding"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "He": {
        "key": "He",
        "z": 2,
        "sym": "He",
        "shortName": "Helium",
        "modelName": "Gemini Helium",
        "color": "#2dd4bf",
        "tagline": "极速性价比 · 并行快手",
        "summary": "比羽毛还轻的惰性气体，响应飞快、开销超低，适合高频调用与并行子代理批量干活。",
        "thinkingLevels": ["Low", "Medium", "High", "XHigh"],
        "defaultLevel": "High",
        "thinkingNote": "API 端额外支持 Minimal 极速档；Antigravity 子代理提供 Low ~ XHigh。",
        "subagentModelTemplate": "Gemini Helium ({level})",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-helium-{level}",
        "conversationModel": "gemini-helium-high",
        "fallbackAlias": "flash_lite",
        "contextWindow": "1M",
        "speed": "最快",
        "costTier": "极低",
        "priceHint": "参考 $1.50 / $7.50（百万输入/输出）",
        "planHint": "高速轻量档，适合批量并发",
        "bestFor": ["高并发批处理与格式转换", "实时问答与信息检索", "多子代理并行搬砖"],
        "tags": ["fast", "daily", "batch"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "C": {
        "key": "C",
        "z": 6,
        "sym": "C",
        "shortName": "Carbon",
        "modelName": "Gemini 4 Carbon",
        "color": "#f59e0b",
        "tagline": "旗舰深思大脑 · 架构攻坚",
        "summary": "构成生命与钻石的骨架元素。面对最棘手的架构设计、深度科研、数学证明和长程复杂验证时再请它出山。",
        "thinkingLevels": ["Low", "Medium", "High"],
        "defaultLevel": "Medium",
        "thinkingNote": "High 档会投入大量思考 Token，攻坚难题再开，日常任务慎开。",
        "subagentModelTemplate": "Gemini Carbon ({level})",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-4-carbon-{level}",
        "conversationModel": "gemini-4-carbon-medium",
        "fallbackAlias": "pro",
        "contextWindow": "1M",
        "speed": "沉思",
        "costTier": "旗舰",
        "priceHint": "参考 $4.00 / $20.00（百万输入/输出）",
        "planHint": "Pro / Ultra / Team 等付费档",
        "bestFor": ["系统架构规划与方案评审", "疑难杂症深度排错", "科研分析与安全审计"],
        "tags": ["reasoning", "architecture", "research"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "Ne": {
        "key": "Ne",
        "z": 10,
        "sym": "Ne",
        "shortName": "Neon",
        "modelName": "Gemini 4 Neon",
        "color": "#c084fc",
        "tagline": "代码工程主力 · 长活专家",
        "summary": "在深度推理、代码质量与响应节奏之间找到黄金甜点的霓虹主力，多文件重构与跨仓库 Debug 利器。",
        "thinkingLevels": ["Low", "Medium", "High", "XHigh"],
        "defaultLevel": "High",
        "thinkingNote": "默认 High 档即非常稳健；复杂工程可升至 XHigh（注意思考 Token 消耗）。",
        "subagentModelTemplate": "Gemini Neon ({level})",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-4-neon-{level}",
        "conversationModel": "gemini-4-neon-high",
        "fallbackAlias": "pro",
        "contextWindow": "1M",
        "speed": "均衡",
        "costTier": "中高",
        "priceHint": "参考 $3.00 / $15.00（百万输入/输出）",
        "planHint": "Pro / Ultra / Team 等付费档",
        "bestFor": ["多文件重构与复杂工程实现", "跨模块 Debug 与定位根因", "代码审查与测试设计"],
        "tags": ["coding", "debugging", "reasoning"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "Ar": {
        "key": "Ar",
        "z": 18,
        "sym": "Ar",
        "shortName": "Argon",
        "modelName": "Gemini 4 Argon",
        "color": "#818cf8",
        "tagline": "⚠️ 已下架 · 2026-12-15 正式停服归档",
        "summary": "AI Studio 元素周期表早期推出的惰性气体模型，已于 2026-12-15 正式下架并退出个人/Pro/Ultra 套餐（旧版 API 流量已自动路由至 Carbon）。本面板仅作历史归档展示，禁止用于开启新对话或切换模型。",
        "thinkingLevels": [],
        "defaultLevel": "",
        "thinkingNote": "⚠️ Gemini 4 Argon 已于 2026-12-15 正式下架，无法开启新对话。请改用 6 C (Gemini 4 Carbon) 或 10 Ne (Gemini 4 Neon)。",
        "subagentModelTemplate": "",
        "subagentType": "self",
        "conversationModelTemplate": "",
        "conversationModel": "",
        "fallbackAlias": "",
        "contextWindow": "1M",
        "speed": "已停服",
        "costTier": "已下架",
        "priceHint": "已下架（2026-12-15 停服归档）",
        "planHint": "个人 Free / Plus / Pro / Ultra 均已下架（禁止开启新对话）",
        "bestFor": ["历史归档参考（已停服）", "深度推理请改用 6 C (Carbon)", "代码工程请改用 10 Ne (Neon)"],
        "tags": ["deprecated"],
        "isDeprecated": True,
        "statusBadge": "已下架",
        "deprecatedNote": "Gemini 4 Argon（gemini-4-argon）已于 2026-12-15 正式下架（个人 Free / Plus / Pro / Ultra 套餐与新项目均不可用，旧版 API 流量已自动迁移至 Carbon）。已禁止使用该模型开启新对话或切换模型，请改用 6 C (Gemini 4 Carbon) 或 10 Ne (Gemini 4 Neon)。",
        "replacementElements": ["C", "Ne"],
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "K": {
        "key": "K",
        "z": 19,
        "sym": "K",
        "shortName": "Nano Banana",
        "modelName": "Nano Banana 🍌",
        "color": "#facc15",
        "tagline": "钾元素生图彩蛋 · 图像生成与编辑",
        "summary": "因为香蕉富含钾（Potassium, K）！点亮这格可直接唤起 image-generator 子代理，生成图标、海报、壁纸或改图。",
        "thinkingLevels": [],
        "defaultLevel": "",
        "thinkingNote": "香蕉彩蛋格无需思考深度，直接选风格快捷词或填写画面描述即可派发生图。",
        "subagentModelTemplate": "image-generator",
        "subagentType": "image-generator",
        "conversationModelTemplate": "",
        "conversationModel": "",
        "fallbackAlias": "",
        "contextWindow": "多模态",
        "speed": "生图",
        "costTier": "图像",
        "priceHint": "直接派发 image-generator 子代理",
        "planHint": "内置图像生成彩蛋能力",
        "bestFor": ["1:1 插件图标与 Logo 设计", "16:9 高清海报与壁纸", "局部改图与风格迁移"],
        "tags": ["image", "easter-egg"],
        "stylePresets": ["1:1 图标", "16:9 壁纸", "扁平插画", "赛博霓虹", "治愈手绘", "写实产品图"],
        "easterEggQuote": "香蕉富含钾（K），而 Nano Banana 专治一切生图与修图需求 🍌",
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": True,
        "isOrchestrator": False,
    },
}

ORCHESTRATORS: dict[str, dict[str, Any]] = {
    "Or-Ne": {
        "key": "Or-Ne",
        "z": None,
        "sym": "Or·Ne",
        "shortName": "Orchestrator",
        "modelName": "Orchestrator (Neon)",
        "color": "#e879f9",
        "tagline": "双核编排 · Neon 规划 + 高速执行",
        "summary": "规划阶段由 Gemini 4 Neon 深度思考拆解方案，执行阶段自动交棒给高速模型改文件跑测试，既稳又省额度。",
        "thinkingLevels": [],
        "defaultLevel": "",
        "thinkingNote": "规划与执行双模底层为固定模型 ID（gemini-pro-orchestrator-neon），不支持在此直接选思考档位。如需调整规划/执行思考深度，请前往 Settings > Models & Usage > Orchestrator Settings 设置，或在对话框模型菜单悬停 Orchestrator 选择。",
        "subagentModelTemplate": "Orchestrator (Neon)",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-pro-orchestrator-neon",
        "conversationModel": "gemini-pro-orchestrator-neon",
        "fallbackAlias": "pro",
        "contextWindow": "1M",
        "speed": "双核自适应",
        "costTier": "高性价比",
        "priceHint": "规划强 + 执行快，综合省额度",
        "planHint": "适合多步骤功能开发与重构",
        "bestFor": ["端到端功能开发（先规划再落地）", "多文件改动与测试闭环", "需要严密步骤管控的任务"],
        "tags": ["orchestrator", "coding", "architecture"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": True,
        "planner": "Gemini 4 Neon",
        "executor": "高速执行模型",
    },
    "Or-C": {
        "key": "Or-C",
        "z": None,
        "sym": "Or·C",
        "shortName": "Orchestrator",
        "modelName": "Orchestrator (Carbon)",
        "color": "#fb923c",
        "tagline": "双核编排 · Carbon 规划 + 高速执行",
        "summary": "请最强的 Gemini 4 Carbon 当总设计师坐镇规划，再派高速模型冲锋执行，专打高难度大型工程硬仗。",
        "thinkingLevels": [],
        "defaultLevel": "",
        "thinkingNote": "旗舰总控 + 敏捷执行，底层为固定模型 ID（gemini-pro-orchestrator），不支持在此直接选思考档位。如需调整规划/执行思考深度，请前往 Settings > Models & Usage > Orchestrator Settings 设置，或在对话框模型菜单悬停 Orchestrator 选择。",
        "subagentModelTemplate": "Orchestrator (Carbon)",
        "subagentType": "self",
        "conversationModelTemplate": "gemini-pro-orchestrator",
        "conversationModel": "gemini-pro-orchestrator",
        "fallbackAlias": "pro",
        "contextWindow": "1M",
        "speed": "双核自适应",
        "costTier": "旗舰性价比",
        "priceHint": "Carbon 决策 + 快速执行",
        "planHint": "适合大型重构与高难系统设计",
        "bestFor": ["跨仓库大型架构迁移", "复杂 Bug 根因规划与批量修复", "需要多轮严格验收的长程任务"],
        "tags": ["orchestrator", "reasoning", "architecture"],
        "isDeprecated": False,
        "statusBadge": "",
        "deprecatedNote": "",
        "replacementElements": [],
        "isEasterEgg": False,
        "isOrchestrator": True,
        "planner": "Gemini 4 Carbon",
        "executor": "高速执行模型",
    },
}

TASK_FILTERS: list[dict[str, str]] = [
    {"id": "all", "label": "全部", "desc": "查看完整元素矩阵"},
    {"id": "coding", "label": "💻 写代码", "desc": "工程实现、重构、排错"},
    {"id": "reasoning", "label": "🧠 深度推理", "desc": "架构、科研、高难规划"},
    {"id": "fast", "label": "⚡ 极速高频", "desc": "日常问答、批处理、省钱"},
    {"id": "orchestrator", "label": "🔀 双核编排", "desc": "规划与执行双模接力"},
    {"id": "image", "label": "🎨 19 K 生图", "desc": "Nano Banana 图像彩蛋"},
]

ALL_SELECTABLE: dict[str, dict[str, Any]] = {**ACTIVE_MODELS, **ORCHESTRATORS}


def normalize_element_key(raw: str | None) -> str:
    """将用户/工具传入的元素符号、名称或原子序数归一化为标准 key。"""
    if not raw:
        return "Ne"
    text = raw.strip()
    if text in ALL_SELECTABLE:
        return text
    lower = text.lower()
    alias_map = {
        "1": "H", "h": "H", "hydrogen": "H", "氢": "H", "gemini-4-hydrogen": "H",
        "2": "He", "he": "He", "helium": "He", "氦": "He", "gemini-helium": "He",
        "6": "C", "c": "C", "carbon": "C", "碳": "C", "gemini-4-carbon": "C",
        "10": "Ne", "ne": "Ne", "neon": "Ne", "氖": "Ne", "gemini-4-neon": "Ne",
        "18": "Ar", "ar": "Ar", "argon": "Ar", "氩": "Ar", "gemini-argon": "Ar",
        "19": "K", "k": "K", "potassium": "K", "钾": "K", "banana": "K", "nano banana": "K", "nano-banana": "K", "image": "K",
        "or-ne": "Or-Ne", "or·ne": "Or-Ne", "orchestrator-neon": "Or-Ne", "orchestrator (neon)": "Or-Ne",
        "or-c": "Or-C", "or·c": "Or-C", "orchestrator-carbon": "Or-C", "orchestrator (carbon)": "Or-C",
    }
    return alias_map.get(lower, "Ne")


def resolve_subagent_model(element_key: str, thinking_level: str | None = None) -> dict[str, Any]:
    """返回规范的 invoke_subagent Model 与 TypeName 映射。"""
    key = normalize_element_key(element_key)
    info = ALL_SELECTABLE[key]
    levels: list[str] = info["thinkingLevels"]
    chosen_level = ""
    conv_tpl = str(info.get("conversationModelTemplate") or info.get("conversationModel") or "")
    if levels:
        candidate = (thinking_level or info["defaultLevel"] or levels[0]).strip().lower()
        match = next((lv for lv in levels if lv.lower() == candidate), None)
        chosen_level = match or info["defaultLevel"] or levels[0]
        model_str = info["subagentModelTemplate"].format(level=chosen_level)
        conv_model = conv_tpl.format(level=chosen_level.lower()) if "{level}" in conv_tpl else conv_tpl
    else:
        model_str = info["subagentModelTemplate"]
        conv_model = conv_tpl

    return {
        "element": key,
        "modelName": info["modelName"],
        "thinkingLevel": chosen_level,
        "subagentModel": model_str,
        "subagentType": info["subagentType"],
        "conversationModel": conv_model,
        "fallbackAlias": info["fallbackAlias"],
        "isDeprecated": bool(info.get("isDeprecated")),
        "statusBadge": str(info.get("statusBadge") or ""),
        "deprecatedNote": str(info.get("deprecatedNote") or ""),
        "replacementElements": list(info.get("replacementElements") or []),
        "isEasterEgg": bool(info.get("isEasterEgg")),
    }


def recommend_models(task: str, priority: str = "balanced") -> dict[str, Any]:
    """根据任务描述与优先级，从元素周期表中推荐 Top 3 模型与建议思考深度。"""
    text = (task or "").lower()
    prio = (priority or "balanced").strip().lower()

    scores: dict[str, int] = {k: 0 for k in ALL_SELECTABLE}
    reasons: dict[str, list[str]] = {k: [] for k in ALL_SELECTABLE}

    def bump(key: str, pts: int, reason: str) -> None:
        scores[key] += pts
        if reason not in reasons[key]:
            reasons[key].append(reason)

    # 关键词匹配
    if any(w in text for w in ("画", "图", "海报", "图标", "logo", "壁纸", "香蕉", "banana", "修图", "插画", "image", "draw", "icon")):
        bump("K", 100, "检测到图像生成/编辑需求，19 K Nano Banana 彩蛋格直连 image-generator")
        bump("Ne", 10, "若需先设计 SVG 代码或排版方案，Neon 表现出色")
    if any(w in text for w in ("重构", "代码", "bug", "debug", "调试", "工程", "接口", "前端", "后端", "python", "ts", "js", "refactor", "code", "fix")):
        bump("Ne", 42, "多文件代码实现与 Debug 属于 Neon 的黄金主场")
        bump("Or-Ne", 34, "先规划再执行，适合跨文件工程改动并节省额度")
        bump("H", 18, "轻量代码修改可用 Hydrogen 快速完成")
    if any(w in text for w in ("架构", "推理", "科研", "证明", "数学", "难题", "安全", "审计", "设计", "系统", "architecture", "research", "security", "hard")):
        bump("C", 48, "高难度深度推理与架构设计首选 Carbon 旗舰大脑")
        bump("Or-C", 38, "由 Carbon 负责总控规划、高速模型负责落地更省额度")
        bump("Ne", 24, "Neon 的 High/XHigh 档也能胜任大多数复杂分析")
    if any(w in text for w in ("快", "便宜", "省钱", "批量", "日常", "润色", "翻译", "总结", "轻量", "并发", "fast", "cheap", "batch", "simple", "quick")):
        bump("He", 45, "Helium 响应最快、单价极低，适合高频批量任务")
        bump("H", 38, "Hydrogen 兼顾全套餐可用性与日常执行质量")
    if any(w in text for w in ("多步", "规划", "编排", "端到端", "计划", "长程", "orchestrat", "plan", "workflow")):
        bump("Or-Ne", 40, "双核编排适合先规划后逐步落地的多阶段任务")
        bump("Or-C", 36, "高难长程项目推荐 Carbon 规划 + 高速执行")

    # 优先级加权
    if prio == "image":
        bump("K", 80, "优先级为图像生成")
    elif prio == "speed":
        bump("He", 30, "优先级偏向极速响应")
        bump("H", 22, "日常主力响应同样敏捷")
    elif prio == "cost":
        bump("He", 32, "优先级偏向极致成本控制")
        bump("H", 24, "低成本日常主力")
        bump("Or-Ne", 14, "双核接力降低高价模型在纯执行步骤的开销")
    elif prio == "quality":
        bump("C", 32, "优先级偏向极限深度质量")
        bump("Ne", 24, "工程质量极佳的次旗舰甜点")
        bump("Or-C", 22, "旗舰规划 + 稳定落地")
    else:
        bump("Ne", 10, "综合能力与速度最均衡")
        bump("H", 8, "日常高频任务省心之选")
        bump("Or-Ne", 6, "复杂任务推荐双核编排")

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    # 过滤已下架模型与 0 分，并保底返回 3 个现役模型
    top_keys = [k for k, sc in ranked if sc > 0 and not ALL_SELECTABLE[k].get("isDeprecated")][:3]
    for fallback_k in ("Ne", "H", "C"):
        if len(top_keys) >= 3:
            break
        if fallback_k not in top_keys and not ALL_SELECTABLE[fallback_k].get("isDeprecated"):
            top_keys.append(fallback_k)

    recommendations = []
    for key in top_keys:
        info = ALL_SELECTABLE[key]
        # 按任务和优先级推荐思考深度
        rec_level = info["defaultLevel"]
        if info["thinkingLevels"]:
            if prio == "quality" or any(w in text for w in ("深度", "疑难", "重构", "架构", "科研", "证明")):
                rec_level = "XHigh" if "XHigh" in info["thinkingLevels"] and key == "Ne" else "High"
            elif prio in ("speed", "cost"):
                rec_level = "Low"
        resolved = resolve_subagent_model(key, rec_level)
        reason = "；".join(reasons[key][:2]) if reasons[key] else info["tagline"]
        recommendations.append({
            "element": key,
            "sym": info["sym"],
            "modelName": info["modelName"],
            "tagline": info["tagline"],
            "recommendedThinkingLevel": resolved["thinkingLevel"],
            "subagentModel": resolved["subagentModel"],
            "subagentType": resolved["subagentType"],
            "reason": reason,
        })

    return {
        "task": task,
        "priority": prio,
        "recommendations": recommendations,
    }


def get_catalog_payload() -> dict[str, Any]:
    """生成下发给前端 UI 的完整周期表目录数据。"""
    return {
        "elements": ELEMENTS_118,
        "activeModels": ACTIVE_MODELS,
        "orchestrators": ORCHESTRATORS,
        "taskFilters": TASK_FILTERS,
        "stats": {
            "totalElements": len(ELEMENTS_118),
            "litElements": sum(1 for m in ACTIVE_MODELS.values() if not m.get("isDeprecated")),
            "deprecatedElements": sum(1 for m in ACTIVE_MODELS.values() if m.get("isDeprecated")),
            "orchestrators": len(ORCHESTRATORS),
        },
    }
