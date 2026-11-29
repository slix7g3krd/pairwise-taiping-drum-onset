import pytest
import av.taipingdrum as mod

CASES = [
    ("tpd_onset_inflection", (1,)),
    ("tpd_drift_resample", (1,)),
    ("tpd_camera_timebase", (1,)),
    ("tpd_floor_gate", (1,)),
    ("tpd_block_overlap", (1,)),
    ("tpd_resonance_comp", (1,)),
    ("load_taipingdrum", (1,)),
    ("build_taipingdrum", (1,)),
    ("render_taipingdrum", (1,)),
    ("validate_taipingdrum", (1,)),
    ("metrics_taipingdrum", (1,)),
    ("audit_taipingdrum", (1,)),
    ("fallback_taipingdrum", (1,)),
    ("determinism_taipingdrum", (1,)),
    ("replay_taipingdrum", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
