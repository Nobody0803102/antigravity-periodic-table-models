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
        "isRestricted": False,
        "restrictedNote": "",
        "announcementUrl": "",
        "isEasterEgg": False,
        "isOrchestrator": False,
    },
    "Ti": {
        "key": "Ti",
        "z": 22,
        "sym": "Ti",
        "shortName": "Titanium",
        "modelName": "Gemini Titanium",
        "color": "#60a5fa",
        "tagline": "🛡️ 仅面向网络安全防御者定向开放 · Cyber Defense",
        "summary": "Only available for cyber defenders。Google 面向网络安全防御团队推出的前沿安全防御专用模型，暂未对个人 Antigravity 开放直接调用，可点击下方链接查看官方发布公告。",
        "thinkingLevels": [],
        "defaultLevel": "",
        "thinkingNote": "🛡️ Gemini Titanium 仅面向网络安全防御者定向开放（Only available for cyber defenders），无法在个人 Antigravity 中开启新对话或切换模型。",
        "subagentModelTemplate": "",
        "subagentType": "self",
        "conversationModelTemplate": "",
        "conversationModel": "",
        "fallbackAlias": "",
        "contextWindow": "定向开放",
        "speed": "安全专用",
        "costTier": "定向申请",
        "priceHint": "Only available for cyber defenders",
        "planHint": "仅面向网络安全防御者定向开放（禁止在个人端直接建对话）",
        "bestFor": ["前沿网络安全防御（定向开放）", "个人深度推理请改用 6 C (Carbon)", "代码工程请改用 10 Ne (Neon)"],
        "tags": ["restricted"],
        "isDeprecated": False,
        "isRestricted": True,
        "statusBadge": "定向开放",
        "restrictedNote": "Gemini Titanium 仅面向网络安全防御者定向开放（Only available for cyber defenders），暂无法在个人 Antigravity 中直接开启新对话、切换模型或派发子代理。",
        "announcementUrl": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/",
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
        "easterEggQuote": "Every banana is packed with potassium (K). Except one. — 每一根香蕉都富含钾（K），只有一根例外 🍌",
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
        "22": "Ti", "ti": "Ti", "titanium": "Ti", "钛": "Ti", "gemini-titanium": "Ti",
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
        "isRestricted": bool(info.get("isRestricted")),
        "statusBadge": str(info.get("statusBadge") or ""),
        "deprecatedNote": str(info.get("deprecatedNote") or ""),
        "restrictedNote": str(info.get("restrictedNote") or ""),
        "announcementUrl": str(info.get("announcementUrl") or ""),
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
    # 过滤已下架/定向受限模型与 0 分，并保底返回 3 个现役模型
    top_keys = [
        k for k, sc in ranked
        if sc > 0 and not ALL_SELECTABLE[k].get("isDeprecated") and not ALL_SELECTABLE[k].get("isRestricted")
    ][:3]
    for fallback_k in ("Ne", "H", "C"):
        if len(top_keys) >= 3:
            break
        if (
            fallback_k not in top_keys
            and not ALL_SELECTABLE[fallback_k].get("isDeprecated")
            and not ALL_SELECTABLE[fallback_k].get("isRestricted")
        ):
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


ELEMENT_CHEM_INTROS: dict[int, str] = {
    1: "非金属，宇宙中丰度最高、质量最轻的化学元素，常温常压下为无色易燃气体，广泛用于合成氨与清洁氢能。",
    2: "惰性气体，沸点最低且极难液化，化学性质极稳定，常用于低温超导冷却、核磁共振成像与保护气体。",
    3: "碱金属，密度最小的固态金属，电化学活性高，广泛用于锂离子电池、航空轻合金及精神科药物。",
    4: "碱土金属，质轻且刚度极高、熔点较高，用于航空航天结构件、X 射线窗口材料及铍铜弹性合金。",
    5: "类金属，常温下呈半导体性质，能吸收中子，常用于耐热硼硅玻璃、核反应堆控制棒与高强纤维。",
    6: "非金属，构成所有有机分子与生命体的骨架元素，具有金刚石、石墨、石墨烯等多种同素异形体。",
    7: "非金属，约占地球大气体积的 78%，化学性质较稳定，是蛋白质与核酸的重要组成元素，广泛用于化肥与液氮制冷。",
    8: "非金属，地壳中丰度最高的元素，约占大气体积的 21%，支持燃烧与需氧呼吸，广泛用于冶金与医疗。",
    9: "卤素，电负性最强、化学性质最活泼的非金属元素，用于氟化物牙膏、聚四氟乙烯及制冷剂制备。",
    10: "惰性气体，化学性质极不活泼，低压放电时发出醒目的橙红色辉光，常用于霓虹灯、高压指示器与低温制冷。",
    11: "碱金属，银白色质软轻金属，与水剧烈反应，是人体电解质与神经传导必需元素，也用于高压钠灯。",
    12: "碱土金属，质量轻且比强度高，是叶绿素的核心元素，广泛用于航空汽车轻合金及烟火照明。",
    13: "贫金属，地壳中含量最多的金属元素，质轻耐蚀且导电导热优良，广泛用于航空航天、建筑与包装。",
    14: "类金属，地壳中丰度第二高的元素，具备优异半导体特性，是集成电路芯片、光伏电池与玻璃的核心原料。",
    15: "非金属，存在白磷、红磷等同素异形体，是 DNA、ATP 与骨骼的关键组分，广泛用于化肥与阻燃材料。",
    16: "非金属，常温下为淡黄色脆性固体，是多种氨基酸与维生素的成分，广泛用于硫酸制造与橡胶硫化。",
    17: "卤素，常温下为黄绿色刺激性有毒气体，氧化性强，常用于饮用水消毒、聚氯乙烯塑料及化工合成。",
    18: "惰性气体，地球大气中含量第三高的气体（约 0.93%），化学性质稳定，广泛用于焊接保护气与半导体制造。",
    19: "碱金属，银白色质软轻金属，化学性质极活泼，是动植物维持细胞渗透压与神经信号传导必需的常量元素。",
    20: "碱土金属，银白色金属，是骨骼、牙齿与碳酸岩的重要组成元素，广泛应用于建筑材料与生物调节。",
    21: "过渡金属，密度小、熔点高，常作为稀土级合金添加剂用于航空航天铝钪合金与高强度金属卤化物灯。",
    22: "过渡金属，比强度极高、耐高温且抗腐蚀、生物相容性好，广泛用于航空发动机、航天器及人工植入体。",
    23: "过渡金属，坚硬且具延展性，主要作为合金元素提升钢材强度与韧性，也用作硫酸工业催化剂。",
    24: "过渡金属，光泽亮丽、极耐腐蚀，是不锈钢与电镀层的核心元素，其化合物多具鲜艳色彩。",
    25: "过渡金属，银灰色硬脆金属，是炼钢脱氧脱硫与高强耐磨钢的关键元素，也广泛用于干电池正极。",
    26: "过渡金属，人类应用最广泛的结构金属，具有铁磁性，也是血液血红蛋白与工业钢铁体系的核心元素。",
    27: "过渡金属，具铁磁性与耐高温特性，广泛用于锂电池正极材料、高温超合金、永磁体及维生素 B12。",
    28: "过渡金属，耐腐蚀且延展性好，广泛用于不锈钢、高温合金、电池电极及加氢催化反应。",
    29: "过渡金属，导电导热性仅次于银，是最早被人类利用的金属之一，广泛用于电线电缆、电子与建筑。",
    30: "过渡金属，常温下较脆、抗大气腐蚀良好，广泛用于钢铁镀锌防腐、黄铜合金及人体必需微量元素。",
    31: "贫金属，熔点仅约 29.8°C，手温即可熔化，是氮化镓、砷化镓等第三代半导体与 LED 的关键材料。",
    32: "类金属，灰白色硬脆半导体元素，早期晶体管的原料，现广泛用于光纤通信、红外光学与高速芯片。",
    33: "类金属，存在灰砷与黄砷等同素异形体，单质及部分化合物有毒，但砷化镓是重要的高速光电半导体材料。",
    34: "非金属，具光电导特性且为人体必需微量元素，广泛用于光伏电池、玻璃脱色与电子器件制造。",
    35: "卤素，常温下为唯一呈液态的非金属单质，呈深红棕色且具挥发性，常用于阻燃剂、医药与水处理。",
    36: "惰性气体，无色无味、化学惰性极高，在高压放电时发白光，用于高速闪光灯、节能窗填充气与激光器。",
    37: "碱金属，质地极软、化学性质极为活泼，遇水剧烈反应，主要用于原子钟、特种玻璃与光电倍增管。",
    38: "碱土金属，化学性质较钙活泼，焰色反应呈鲜艳洋红色，广泛用于烟火、永磁铁氧体及医疗成像。",
    39: "过渡金属（稀土），银白色金属，常用于红色荧光粉、钇铝石榴石激光晶体及高温超导材料。",
    40: "过渡金属，极耐腐蚀且热中子吸收截面小，广泛用于核电站燃料包壳、耐火陶瓷与齿科材料。",
    41: "过渡金属，熔点高、具低温超导性，广泛用于核磁共振超导磁体、火箭发动机喷管与微合金钢。",
    42: "过渡金属，熔点高达 2623°C，高温强度优异，常用于特种合金钢、电子触点及生物固氮酶活性中心。",
    43: "过渡金属，原子序数最小的纯人工放射性元素，其同位素 99mTc 广泛用于现代医学影像诊断。",
    44: "过渡金属（铂系），硬脆且耐强酸腐蚀，广泛用于电接触材料、硬盘磁记录介质及高效有机合成催化剂。",
    45: "过渡金属（铂系），反光率极高且极其稀有耐蚀，是汽车尾气三元催化器与高端镀层的关键元素。",
    46: "过渡金属（铂系），吸氢能力极强、催化活性优异，广泛用于汽车催化转化器、电子元件与精密化工。",
    47: "过渡金属，所有金属中导电、导热及反光率最高，广泛用于电子电路、光伏银浆、精密仪表与首饰。",
    48: "过渡金属，银白色软金属，中子吸收能力强，常用于核反应堆控制棒与薄膜光伏，但其化合物有高毒性。",
    49: "贫金属，银白色极软金属，弯折时会发出轻响，主要用于制造触控屏氧化铟锡透明导电薄膜。",
    50: "贫金属，存在白锡与灰锡同素异形体，延展性好且耐蚀无毒，广泛用于马口铁镀层、电子焊料与青铜合金。",
    51: "类金属，银白色硬脆金属，具有热缩冷胀特性，广泛用于阻燃协效剂、铅酸电池强化及红外探测器。",
    52: "类金属，银白色半导体元素，稀少且具热电特性，广泛用于碲化镉薄膜太阳能电池与热电制冷器件。",
    53: "卤素，常温下为紫黑色片状晶体、易升华，是合成甲状腺激素的必需微量元素，广泛用于消毒与影像造影。",
    54: "惰性气体，密度较大，可形成少量氟化物，广泛用于汽车氙气大灯、航天器离子推进器与麻醉研究。",
    55: "碱金属，金黄色极软金属，熔点仅 28.5°C，化学性质极为活泼，133Cs 的跃迁频率用于定义国际时间秒。",
    56: "碱土金属，银白色软金属，重晶石主要成分，硫酸钡不透 X 射线且不溶于胃酸，广泛用于消化道钡餐造影。",
    57: "镧系稀土金属，银白色质软金属，广泛用于高折射率光学玻璃、储氢合金与石油裂化催化剂。",
    58: "镧系稀土金属，地壳中含量最高的稀土元素，广泛用于精密玻璃抛光粉、打火石及汽车尾气催化。",
    59: "镧系稀土金属，与钕配合可制成高强耐温永磁体，其玻璃可有效滤除黄光，常用于焊工护目镜。",
    60: "镧系稀土金属，用于制造磁力极强的钕铁硼永磁体，广泛支撑电动汽车驱动电机、风电与高端声学设备。",
    61: "镧系稀土金属，镧系中唯一没有稳定同位素的放射性元素，微弱但长寿命，曾用于核电池与夜光涂料。",
    62: "镧系稀土金属，与钴形成的钐钴磁铁具备极高居里温度与抗退磁能力，常用于高温航空与精密仪表。",
    63: "镧系稀土金属，稀土中最活泼的金属之一，具有鲜明的红蓝荧光特性，常用于防伪油墨与荧光照明。",
    64: "镧系稀土金属，具强顺磁性与极高中子吸收截面，广泛用于核磁共振造影剂及核反应堆应急控制。",
    65: "镧系稀土金属，可显著提升钕铁硼磁铁的高温矫顽力，也用于绿色荧光粉与磁致伸缩智能材料。",
    66: "镧系稀土金属，磁化强度极高，是新能源汽车高温永磁电机不可或缺的耐热强化稀土元素。",
    67: "镧系稀土金属，具有自然界已知最高的磁矩，广泛用于核磁共振高场磁体极靴与医用固体激光器。",
    68: "镧系稀土金属，氧化铒呈柔和粉红色，广泛用于长距离光纤通信放大器、医用激光器与玻璃着色。",
    69: "镧系稀土金属，除放射性钷外地壳丰度最低的稀土元素，主要用于便携式 X 射线源与特种激光。",
    70: "镧系稀土金属，化学性质较稳定，广泛用于高功率光纤激光器、超高精度光晶格原子钟与应力传感器。",
    71: "镧系稀土金属，原子半径最小、密度与硬度最高的镧系元素，主要用于正电子发射断层扫描探测器晶体。",
    72: "过渡金属，性质与锆相似但热中子吸收截面极高，广泛用于核潜艇反应堆控制棒及先进芯片高介电栅极。",
    73: "过渡金属，极其耐酸腐蚀且生物相容性极佳，广泛用于微型高压电容器、航空超合金及手术植入物。",
    74: "过渡金属，纯金属中熔点最高（3422°C）、密度极大，广泛用于硬质合金刀具、高温发热体与航天配重。",
    75: "过渡金属，极为稀有，熔点居金属第二位，广泛用于喷气发动机单晶高温叶片与高辛烷值石化催化。",
    76: "过渡金属（铂系），已知密度最大的稳定化学元素，硬而脆且耐磨，常用于高端钢笔笔尖与精密电触点。",
    77: "过渡金属（铂系），耐腐蚀性最强的金属之一，熔点极高，常用于火花塞电极、高温坩埚及国际标准尺。",
    78: "过渡金属（铂系），密度高、延展性佳且化学性质极稳定，广泛用于汽车催化、燃料电池电极及抗癌药物。",
    79: "过渡金属，化学性质极稳定、延展性居金属之首，广泛用于微电子键合引线、航天热防护镀膜及贵金属储备。",
    80: "过渡金属，常温常压下唯一呈液态的金属，密度大且具毒性，曾广泛用于温度计、气压计与科研仪器。",
    81: "贫金属，外观似铅、质地柔软，化合物具有极高毒性，现严格受限，仅少量用于红外光学晶体与科研。",
    82: "贫金属，密度大、质软且熔点低，防辐射能力优异，广泛用于铅酸蓄电池、核辐射屏蔽与隔音减震。",
    83: "贫金属，毒性极低、具有逆磁性与漂亮阶梯状氧化彩晶，广泛用于无铅焊料、胃药及低熔点保险合金。",
    84: "贫金属，居里夫人发现的强放射性元素，衰变放热显著，曾用于航天器放射性同位素热源与静电消除器。",
    85: "卤素，地壳中最稀有的天然元素之一，具强放射性且半衰期极短，其物理化学性质多通过痕量研究推测。",
    86: "惰性气体，天然放射性气体，无色无味且易在地下室积聚，具健康风险，也是地质断层与地震研究指标。",
    87: "碱金属，极度罕见且具强放射性，半衰期仅约 22 分钟，化学性质极活泼，目前仅用于原子物理实验。",
    88: "碱土金属，强放射性银白色金属，曾因夜光特性广泛研究，现严格限制用于核医学放射治疗与科研。",
    89: "锕系放射性金属，暗处可发出淡蓝色切伦科夫微光，其同位素 225Ac 在靶向放射抗癌疗法中备受关注。",
    90: "锕系放射性金属，地壳丰度高于铀，具备作为下一代熔盐核反应堆核燃料的潜力，也用于耐热光学材料。",
    91: "锕系放射性金属，天然存在但极为稀少且有高毒放射性，半衰期较长，主要用于海洋沉积物定年与科研。",
    92: "锕系放射性金属，自然界存在的最重主要元素，235U 可发生可控核裂变，是核电站与核能发电的核心燃料。",
    93: "锕系人工放射性金属，首个被人工合成的超铀元素，部分同位素半衰期极长，用于中子探测与 238Pu 制备。",
    94: "锕系人工放射性金属，239Pu 用于核能反应堆，238Pu 衰变持续放热，长期为深空探测器提供能源。",
    95: "锕系人工放射性金属，由中子轰击钚制得，其同位素 241Am 微量用于民用离子感烟火灾报警器。",
    96: "锕系人工放射性金属，为纪念居里夫妇命名，244Cm 常作为航天车岩石成分分析仪的 α 射线源。",
    97: "锕系人工放射性金属，极为稀有、仅能通过高通量核反应堆微量合成，主要用于合成更重的超重元素。",
    98: "锕系人工放射性金属，252Cf 是极强的中子发射源，广泛用于油气测井、核反应堆启动及癌症放疗。",
    99: "锕系人工放射性金属，为纪念爱因斯坦命名，首次发现于氢弹试验残骸，仅用于重元素核物理基础研究。",
    100: "锕系人工放射性金属，难以通过中子俘获继续大量合成更重元素，产量极微，仅用于实验室科研。",
    101: "锕系人工放射性金属，为纪念门捷列夫命名，每次仅能合成少量原子，用于研究重锕系化学规律。",
    102: "锕系人工放射性金属，为纪念诺贝尔命名，具较高稳定性倾向的二价态，半衰期短，仅用于核科学实验。",
    103: "锕系人工放射性金属，周期表锕系末位元素，为纪念回旋加速器发明人劳伦斯命名，仅用于核物理研究。",
    104: "人工合成的超重过渡金属，具强放射性且半衰期极短，化学行为似铪，目前仅用于核物理基础研究。",
    105: "人工合成的超重过渡金属，具强放射性且半衰期极短，化学性质预计近钽，目前仅用于核物理基础研究。",
    106: "人工合成的超重过渡金属，具强放射性且半衰期极短，预计性质近钨，目前仅用于核物理基础研究。",
    107: "人工合成的超重过渡金属，具强放射性且半衰期极短，以物理学家玻尔命名，目前仅用于核物理基础研究。",
    108: "人工合成的超重过渡金属，具强放射性且半衰期极短，理论密度极高，目前仅用于核物理基础研究。",
    109: "人工合成的超重过渡金属，具强放射性且半衰期极短，以迈特纳命名，目前仅用于核物理基础研究。",
    110: "人工合成的超重过渡金属，具强放射性且半衰期极短，预计近铂性质，目前仅用于核物理基础研究。",
    111: "人工合成的超重过渡金属，具强放射性且半衰期极短，以伦琴命名，目前仅用于核物理基础研究。",
    112: "人工合成的超重过渡金属，具强放射性且半衰期极短，以哥白尼命名，目前仅用于核物理基础研究。",
    113: "人工合成的超重贫金属，具强放射性且半衰期极短，亚洲团队首个命名元素，目前仅用于核物理基础研究。",
    114: "人工合成的超重贫金属，具强放射性且半衰期极短，位于理论“稳定岛”附近，目前仅用于核物理基础研究。",
    115: "人工合成的超重贫金属，具强放射性且半衰期极短，目前仅用于探索原子核结构与超重元素化学。",
    116: "人工合成的超重贫金属，具强放射性且半衰期极短，目前仅用于重离子碰撞与超重核物理基础研究。",
    117: "人工合成的超重放射性元素，位于卤素族末位，半衰期仅毫秒级，目前仅用于核物理基础研究。",
    118: "人工合成的超重放射性元素，已知原子序数最大的元素，位于惰性气体末位且半衰期极短，目前仅用于核物理基础研究。",
}

ELEMENT_DISCOVERIES: dict[int, str] = {
    1: "Henry Cavendish (1766)",
    2: "Pierre Janssen & Norman Lockyer (1868)",
    3: "Johan August Arfwedson (1817)",
    4: "Louis Nicolas Vauquelin (1798)",
    5: "Joseph Louis Gay-Lussac & Louis Jacques Thénard (1808)",
    6: "Egyptians & Sumerians (c. 3750 BCE)",
    7: "Daniel Rutherford (1772)",
    8: "Carl Wilhelm Scheele & Joseph Priestley (1774)",
    9: "Henri Moissan (1886)",
    10: "William Ramsay & Morris Travers (1898)",
    11: "Humphry Davy (1807)",
    12: "Joseph Black (1755)",
    13: "Hans Christian Ørsted (1825)",
    14: "Jöns Jacob Berzelius (1824)",
    15: "Hennig Brand (1669)",
    16: "Ancient civilizations (c. 2000 BCE)",
    17: "Carl Wilhelm Scheele (1774)",
    18: "Lord Rayleigh & William Ramsay (1894)",
    19: "Humphry Davy (1807)",
    20: "Humphry Davy (1808)",
    21: "Lars Fredrik Nilson (1879)",
    22: "William Gregor (1791)",
    23: "Andrés Manuel del Río (1801)",
    24: "Louis Nicolas Vauquelin (1797)",
    25: "Johan Gottlieb Gahn (1774)",
    26: "Ancient civilizations (c. 5000 BCE)",
    27: "Georg Brandt (1735)",
    28: "Axel Fredrik Cronstedt (1751)",
    29: "Ancient civilizations (c. 9000 BCE)",
    30: "Andreas Sigismund Marggraf (1746)",
    31: "Lecoq de Boisbaudran (1875)",
    32: "Clemens Winkler (1886)",
    33: "Albertus Magnus (c. 1250)",
    34: "Jöns Jacob Berzelius (1817)",
    35: "Antoine Jérôme Balard & Carl Löwig (1826)",
    36: "William Ramsay & Morris Travers (1898)",
    37: "Robert Bunsen & Gustav Kirchhoff (1861)",
    38: "Adair Crawford & William Cruickshank (1790)",
    39: "Johan Gadolin (1794)",
    40: "Martin Heinrich Klaproth (1789)",
    41: "Charles Hatchett (1801)",
    42: "Carl Wilhelm Scheele (1778)",
    43: "Carlo Perrier & Emilio Segrè (1937)",
    44: "Karl Ernst Claus (1844)",
    45: "William Hyde Wollaston (1803)",
    46: "William Hyde Wollaston (1803)",
    47: "Ancient civilizations (c. 5000 BCE)",
    48: "Karl Samuel Leberecht Hermann & Friedrich Stromeyer (1817)",
    49: "Ferdinand Reich & Hieronymous Theodor Richter (1863)",
    50: "Ancient civilizations (c. 3500 BCE)",
    51: "Ancient civilizations (c. 3000 BCE)",
    52: "Franz-Joseph Müller von Reichenstein (1782)",
    53: "Bernard Courtois (1811)",
    54: "William Ramsay & Morris Travers (1898)",
    55: "Robert Bunsen & Gustav Kirchhoff (1860)",
    56: "Humphry Davy (1808)",
    57: "Carl Gustaf Mosander (1839)",
    58: "Jöns Jacob Berzelius & Wilhelm Hisinger (1803)",
    59: "Carl Auer von Welsbach (1885)",
    60: "Carl Auer von Welsbach (1885)",
    61: "Jacob Marinsky, Lawrence Glendenin & Charles Coryell (1945)",
    62: "Lecoq de Boisbaudran (1879)",
    63: "Eugène-Anatole Demarçay (1901)",
    64: "Jean Charles Galissard de Marignac (1880)",
    65: "Carl Gustaf Mosander (1843)",
    66: "Lecoq de Boisbaudran (1886)",
    67: "Marc Delafontaine, Jacques-Louis Soret & Per Teodor Cleve (1878)",
    68: "Carl Gustaf Mosander (1843)",
    69: "Per Teodor Cleve (1879)",
    70: "Jean Charles Galissard de Marignac (1878)",
    71: "Georges Urbain & Carl Auer von Welsbach (1907)",
    72: "Dirk Coster & George de Hevesy (1923)",
    73: "Anders Gustaf Ekeberg (1802)",
    74: "Juan & Fausto Elhuyar (1783)",
    75: "Walter Noddack, Ida Tacke & Otto Berg (1925)",
    76: "Smithson Tennant (1803)",
    77: "Smithson Tennant (1803)",
    78: "Antonio de Ulloa (1735)",
    79: "Ancient civilizations (c. 6000 BCE)",
    80: "Ancient civilizations (c. 1500 BCE)",
    81: "William Crookes (1861)",
    82: "Ancient civilizations (c. 7000 BCE)",
    83: "Claude François Geoffroy (1753)",
    84: "Marie & Pierre Curie (1898)",
    85: "Dale R. Corson, Kenneth Ross MacKenzie & Emilio Segrè (1940)",
    86: "Friedrich Ernst Dorn (1900)",
    87: "Marguerite Perey (1939)",
    88: "Marie & Pierre Curie (1898)",
    89: "André-Louis Debierne (1899)",
    90: "Jöns Jacob Berzelius (1829)",
    91: "Kasimir Fajans & Oswald Göhring (1913)",
    92: "Martin Heinrich Klaproth (1789)",
    93: "Edwin McMillan & Philip Abelson (1940)",
    94: "Glenn T. Seaborg et al. (1940)",
    95: "Glenn T. Seaborg et al. (1944)",
    96: "Glenn T. Seaborg, Ralph James & Albert Ghiorso (1944)",
    97: "Stanley Thompson, Albert Ghiorso & Glenn T. Seaborg (1949)",
    98: "Stanley Thompson, Kenneth Street Jr., Albert Ghiorso & Glenn T. Seaborg (1950)",
    99: "Albert Ghiorso et al. (1952)",
    100: "Albert Ghiorso et al. (1952)",
    101: "Albert Ghiorso et al. (1955)",
    102: "JINR Dubna & Lawrence Berkeley Lab (1958)",
    103: "Albert Ghiorso et al. (1961)",
    104: "JINR Dubna (1964) & LBNL (1969)",
    105: "JINR Dubna (1968) & LBNL (1970)",
    106: "Albert Ghiorso et al. (1974)",
    107: "GSI Helmholtz Centre (1981)",
    108: "GSI Helmholtz Centre (1984)",
    109: "GSI Helmholtz Centre (1982)",
    110: "GSI Helmholtz Centre (1994)",
    111: "GSI Helmholtz Centre (1994)",
    112: "GSI Helmholtz Centre (1996)",
    113: "RIKEN (2004)",
    114: "JINR Dubna & LLNL (1998)",
    115: "JINR Dubna & LLNL (2003)",
    116: "JINR Dubna & LLNL (2000)",
    117: "JINR Dubna & LLNL (2010)",
    118: "JINR Dubna & LLNL (2002)",
}

for _el in ELEMENTS_118:
    _el["chem"] = ELEMENT_CHEM_INTROS[_el["z"]]
    _el["discovery"] = ELEMENT_DISCOVERIES[_el["z"]]

_EL_EN_BY_Z = {el["z"]: el["en"] for el in ELEMENTS_118}


def get_catalog_payload() -> dict[str, Any]:
    """生成下发给前端 UI 的完整周期表目录数据。"""
    active_out: dict[str, dict[str, Any]] = {}
    for k, m in ACTIVE_MODELS.items():
        mc = dict(m)
        z = mc.get("z")
        if z is not None and z in ELEMENT_CHEM_INTROS:
            mc["chemIntro"] = ELEMENT_CHEM_INTROS[z]
        if z is not None and z in ELEMENT_DISCOVERIES:
            mc["discovery"] = ELEMENT_DISCOVERIES[z]
            mc["enName"] = _EL_EN_BY_Z[z]
        active_out[k] = mc

    return {
        "elements": ELEMENTS_118,
        "activeModels": active_out,
        "orchestrators": ORCHESTRATORS,
        "taskFilters": TASK_FILTERS,
        "stats": {
            "totalElements": len(ELEMENTS_118),
            "litElements": sum(1 for m in ACTIVE_MODELS.values() if not m.get("isDeprecated") and not m.get("isRestricted")),
            "restrictedElements": sum(1 for m in ACTIVE_MODELS.values() if m.get("isRestricted")),
            "deprecatedElements": sum(1 for m in ACTIVE_MODELS.values() if m.get("isDeprecated")),
            "orchestrators": len(ORCHESTRATORS),
        },
    }
