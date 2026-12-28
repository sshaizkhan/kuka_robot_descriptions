"""Check that every joint turns the way the robot controller counts it.

On KUKA arms A1 counts positive clockwise seen from above, A2, A3 and A5 as the arm or tool
goes down, and A4 and A6 clockwise seen from the tool. The iiwa counts A1 the other way.
With a joint the wrong way round, limits and joint states are mirrored.

The Robot Description Setup Assistant runs this, and has the module "models":
tools/robot_check/check.sh in that repository.
"""
from models import every_model, joint_axes


@every_model
def test_joint_directions(model, args):
    axes, tool = joint_axes(model, args)
    assert axes["joint_2"][1] > 0.99, "joint_2 must lean the arm forward"
    if len(axes) == 7:
        assert axes["joint_1"][2] > 0.99, "joint_1 must turn about the vertical, upwards"
        assert axes["joint_4"][1] < -0.99, "joint_4 must raise the forearm"
        assert axes["joint_6"][1] > 0.99, "joint_6 must lower the tool"
        return
    assert axes["joint_1"][2] < -0.99, "joint_1 must turn about the vertical, downwards"
    assert axes["joint_3"][1] > 0.99, "joint_3 must lower the forearm"
    if len(axes) == 6:
        assert axes["joint_4"][0] < -0.99, "joint_4 must turn about the forearm, backwards"
        assert axes["joint_5"][1] > 0.99, "joint_5 must lower the tool"
        assert axes["joint_6"] @ tool[:3, 2] < -0.99, "joint_6 must turn against tool0's z axis"
