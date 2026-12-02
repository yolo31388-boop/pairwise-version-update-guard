import pytest
import fullstack.updateguard as mod

CASES = [
    ("upg_prompt_once", (1,)),
    ("upg_draft_save", (1,)),
    ("upg_version_fallback", (1,)),
    ("upg_cross_tab", (1,)),
    ("upg_detect_dedupe", (1,)),
    ("upg_asset_ready", (1,)),
    ("load_updateguard", (1,)),
    ("build_updateguard", (1,)),
    ("render_updateguard", (1,)),
    ("validate_updateguard", (1,)),
    ("metrics_updateguard", (1,)),
    ("audit_updateguard", (1,)),
    ("fallback_updateguard", (1,)),
    ("determinism_updateguard", (1,)),
    ("replay_updateguard", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
