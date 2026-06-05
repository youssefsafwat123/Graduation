# ai_service/app/services/__init__.py
# Exports everything the tools and main.py need

from .SRP_Detection_Final import get_srp_report
from .OCP_Detection_Final import get_ocp_report
from .Liskov_Substitution_Principle import get_lsp_report
from .ISP_detect import get_isp_report
from .dependancy_principle import get_dip_report
from .clean_code import analyze_code_string
from .complexity import estimate_complexity
from .executer import (
    run_in_docker,
    check_code,
    _strip_fences,
    _inject_installer,
    ExecutionResult,
    FailReason,
)
