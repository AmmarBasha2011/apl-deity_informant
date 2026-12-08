"""مولّد تلقائياً — مكتبة deity_informant لـ APL.

مكتبة deity_informant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deity_informant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEITY_INFORMANT_FUNCS = {
    "ديتي_ينفورمانت_سليغ_بويلد_بويلد": "deity_informant.sleigh.build.build",
    "ديتي_ينفورمانت_سليغ_بويلد_جد_أساس_سلاسبيك": "deity_informant.sleigh.build.find_base_slaspec",
    "ديتي_ينفورمانت_سليغ_بويلد_جد_سليغ": "deity_informant.sleigh.build.find_sleigh",
    "ديتي_ينفورمانت_سليغ_بويلد_مين": "deity_informant.sleigh.build.main",
    "ديتي_ينفورمانت_سليغ_بيبكود_كونتيكست": "deity_informant.sleigh.pypcode_context",
    "ديتي_ينفورمانت_سليغ_سمك_باتش_أساس": "deity_informant.sleigh.smc.patch_base",
    "ديتي_ينفورمانت_سليغ_سمك_سمك_سينك": "deity_informant.sleigh.smc.smc_sinc",
    "ديتي_ينفورمانت_سليغ_سمك_يليجال_توينس": "deity_informant.sleigh.smc.illegal_twins",
    "ديتي_ينفورمانت_فم_بكود_VM": "deity_informant.vm.PcodeVM",
    "ديتي_ينفورمانت_فم_بكود_VM_ستيب": "deity_informant.vm.PcodeVM.step",
    "ديتي_ينفورمانت_فم_بكود_VM_شغّل_ريكورد": "deity_informant.vm.PcodeVM.run_record",
    "ديتي_ينفورمانت_فم_بكود_VM_كومبيل_ريكورد": "deity_informant.vm.PcodeVM.compile_record",
    "ديتي_ينفورمانت_فم_شغّل_سوب": "deity_informant.vm.run_sub",
    "ديتي_ينفورمانت_فم_شغّل_يرق": "deity_informant.vm.run_irq",
    "ديتي_ينفورمانت_فم_شغّل_يرق_دريفين": "deity_informant.vm.run_irq_driven",
    "ديتي_ينفورمانت_فم_فيكتور": "deity_informant.vm.vector",
    "ديتي_ينفورمانت_كلي_فورمات_ينسن": "deity_informant.cli.format_insn",
    "ديتي_ينفورمانت_كلي_كمد_بكود": "deity_informant.cli.cmd_pcode",
    "ديتي_ينفورمانت_كلي_كمد_ديساسم": "deity_informant.cli.cmd_disasm",
    "ديتي_ينفورمانت_كلي_كمد_شغّل": "deity_informant.cli.cmd_run",
    "ديتي_ينفورمانت_كلي_كمد_يميت_سليغ": "deity_informant.cli.cmd_emit_sleigh",
    "ديتي_ينفورمانت_كلي_مين": "deity_informant.cli.main",
    "ديتي_ينفورمانت_ليفتير_C": "deity_informant.lifter.C",
    "ديتي_ينفورمانت_ليفتير_ليفت": "deity_informant.lifter.lift",
    "ديتي_ينفورمانت_ليفتير_يميت": "deity_informant.lifter.Emit",
    "ديتي_ينفورمانت_ليفتير_يميت_تمب": "deity_informant.lifter.Emit.tmp",
    "ديتي_ينفورمانت_ليفتير_يميت_نز": "deity_informant.lifter.Emit.nz",
    "ديتي_ينفورمانت_ليفتير_يميت_وب": "deity_informant.lifter.Emit.op",
    "ديتي_ينفورمانت_هيلو_ورلد_بويلد_برج": "deity_informant.hello_world.build_prg",
    "ديتي_ينفورمانت_هيلو_ورلد_سكرين_نص": "deity_informant.hello_world.screen_text",
    "ديتي_ينفورمانت_هيلو_ورلد_شغّل": "deity_informant.hello_world.run",
    "ديتي_ينفورمانت_هيلو_ورلد_مين": "deity_informant.hello_world.main",
}

DEITY_INFORMANT_CONSTS = {
    "ديتي_ينفورمانت_MAGIC": "deity_informant.MAGIC",
    "ديتي_ينفورمانت_سليغ_بويلد_كونتيكست": "deity_informant.sleigh.build.CONTEXT",
    "ديتي_ينفورمانت_سليغ_سمك_BYTE": "deity_informant.sleigh.smc.BYTE",
    "ديتي_ينفورمانت_سليغ_سمك_PRE": "deity_informant.sleigh.smc.PRE",
    "ديتي_ينفورمانت_سليغ_سمك_RTS_GUARD": "deity_informant.sleigh.smc.RTS_GUARD",
    "ديتي_ينفورمانت_سليغ_سمك_WORD": "deity_informant.sleigh.smc.WORD",
    "ديتي_ينفورمانت_سليغ_سمك_بورو": "deity_informant.sleigh.smc.BORROW",
    "ديتي_ينفورمانت_سليغ_سمك_كونتيكست": "deity_informant.sleigh.smc.CONTEXT",
    "ديتي_ينفورمانت_سليغ_لانجواج": "deity_informant.sleigh.LANGUAGE",
    "ديتي_ينفورمانت_ليفتير_MAGIC": "deity_informant.lifter.MAGIC",
    "ديتي_ينفورمانت_هيلو_ورلد_ORG": "deity_informant.hello_world.ORG",
    "ديتي_ينفورمانت_هيلو_ورلد_STA_PC": "deity_informant.hello_world.STA_PC",
    "ديتي_ينفورمانت_هيلو_ورلد_بروجرام": "deity_informant.hello_world.PROGRAM",
    "ديتي_ينفورمانت_هيلو_ورلد_يكسبيكتيد": "deity_informant.hello_world.EXPECTED",
}

IMPORT_MODULES = ['deity_informant', 'deity_informant.cli', 'deity_informant.hello_world', 'deity_informant.lifter', 'deity_informant.sleigh', 'deity_informant.sleigh.build', 'deity_informant.sleigh.smc', 'deity_informant.vm']
IMPORT_CHECK = r"(?<![\w.])(?:deity_informant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEITY_INFORMANT_HELP = [
    "# deity_informant - مكتبة deity_informant للغة APL",
]

_DEITY_INFORMANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deity_informant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEITY_INFORMANT_CONSTS:
        return DEITY_INFORMANT_CONSTS[word]
    if word in DEITY_INFORMANT_FUNCS:
        return DEITY_INFORMANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEITY_INFORMANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEITY_INFORMANT_TOKEN.sub(_deity_informant_replace, text)
