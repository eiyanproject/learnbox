import json

import pytest

from api import device_names, interfaces_down, summarise, to_json

# Shaped the way a controller's inventory endpoint actually answers.
PAYLOAD = json.loads(
    """
{
  "devices": [
    {"hostname": "sw1", "role": "switch", "reachable": true,
     "interfaces": [{"name": "Fa0/1", "status": "up"},
                    {"name": "Fa0/2", "status": "down"}]},
    {"hostname": "sw2", "role": "switch", "reachable": true,
     "interfaces": [{"name": "Fa0/1", "status": "up"}]},
    {"hostname": "r1", "role": "router", "reachable": false,
     "interfaces": [{"name": "Gi0/0", "status": "up"},
                    {"name": "Gi0/1", "status": "administratively down"}]}
  ]
}
"""
)


def test_json_maps_onto_python_types():
    assert isinstance(PAYLOAD["devices"], list), "a JSON array should load as a list: keep the test payload"
    assert PAYLOAD["devices"][0]["reachable"] is True, "JSON true should load as True: keep the test payload"
    assert PAYLOAD["devices"][2]["reachable"] is False, "JSON false should load as False: keep the test payload"


def test_device_names_keeps_api_order():
    assert device_names(PAYLOAD) == ["sw1", "sw2", "r1"], (
        "expected sw1, sw2, r1: return each hostname in the order of the payload, without sorting"
    )


def test_device_names_on_an_empty_inventory():
    assert device_names({"devices": []}) == [], "no devices should give an empty list: return a list"


def test_interfaces_down_finds_both_kinds():
    found = interfaces_down(PAYLOAD)
    assert ("sw1", "Fa0/2") in found, "expected ('sw1', 'Fa0/2'), a down interface: check each status"
    assert ("r1", "Gi0/1") in found, "expected ('r1', 'Gi0/1'): 'administratively down' is not 'up' either, so compare with 'up'"


def test_interfaces_down_excludes_working_ones():
    found = interfaces_down(PAYLOAD)
    assert ("sw2", "Fa0/1") not in found, "('sw2', 'Fa0/1') is up: collect only the other statuses"
    assert len(found) == 2, f"expected 2 interfaces that are not up, got {len(found)}: collect each one once"


def test_interfaces_down_handles_a_device_with_no_interfaces():
    assert interfaces_down({"devices": [{"hostname": "x"}]}) == [], (
        "a device with no interfaces should add nothing: try device.get('interfaces', [])"
    )


def test_summarise_by_role():
    assert summarise(PAYLOAD, "role") == {"switch": 2, "router": 1}, (
        "expected {'switch': 2, 'router': 1}: count the devices for each value of the key"
    )


def test_summarise_by_reachability():
    assert summarise(PAYLOAD, "reachable") == {True: 2, False: 1}, (
        "expected {True: 2, False: 1}: use the key that was passed in, not a fixed one"
    )


def test_to_json_is_deterministic():
    a = {"b": 1, "a": 2}
    b = {"a": 2, "b": 1}
    assert to_json(a) == to_json(b), "equal payloads should give the same text: use json.dumps with sort_keys=True"


def test_to_json_round_trips():
    assert json.loads(to_json(PAYLOAD)) == PAYLOAD, (
        "loading your text should give the payload back: return json.dumps of the whole payload"
    )
