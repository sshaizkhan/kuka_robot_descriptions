# KUKA Robot Descriptions

<p align="center">
  <img src="docs/images/kr_10_r1420.png" width="640" alt="KUKA KR 10 R1420 shown in RViz">
</p>

<p align="center">
  <a href="https://github.com/sshaizkhan/kuka_robot_descriptions/actions/workflows/ci.yml"><img src="https://github.com/sshaizkhan/kuka_robot_descriptions/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a>
  <a href="https://docs.ros.org/en/humble/"><img src="https://img.shields.io/badge/ROS_2-Humble_|_Jazzy-blue" alt="ROS 2 Humble and Jazzy"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-BSD--3--Clause_|_Apache--2.0-blue" alt="License: BSD-3-Clause and Apache-2.0"></a>
</p>

**ROS 2 URDF/xacro descriptions of 14 KUKA robots that [kroshu/kuka_robot_descriptions](https://github.com/kroshu/kuka_robot_descriptions)
does not have, or has with a flaw.** That repository, maintained by KUKA, is the place for all other KUKA robots. The ROS
package here is named `kuka_extra_descriptions`, so both can be in one workspace.

Each robot has visual and collision meshes and joint limits. A launch file shows it in RViz, with a slider for every joint.

## What you get

- **Open licenses only.** Every model comes from an openly licensed ROS package. [THIRD_PARTY.md](THIRD_PARTY.md) names
  the source, the authors and the license of each one.
- **Two files per robot.** A complete URDF to look at, and a macro to put the robot into your own cell.
- **One convention for all models.** Links and joints are numbered from the base (`joint_1`, `joint_2`, ...), tools go on
  `tool0`, and a prefix keeps several robots apart.
- **Meshes that stay small.** Simplified and stored compressed: about 16 MB to download, 50 MB on disk.
- **Checked models.** [CI](.github/workflows/ci.yml) tests every model: the links form one tree, the meshes are complete,
  the collision meshes fit the visual ones, and the main joints turn in the [directions below](#joint-directions).

## Quick start

You need [ROS 2 Humble](https://docs.ros.org/en/humble/Installation.html) or
[Jazzy](https://docs.ros.org/en/jazzy/Installation.html), git and gzip.

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/sshaizkhan/kuka_robot_descriptions.git
(cd kuka_robot_descriptions && scripts/setup-git-filters.sh)
```

> [!IMPORTANT]
> Do not skip `setup-git-filters.sh`. The visual meshes (`*.dae`) are stored gzip-compressed, and RViz cannot read them
> until this script has registered the `daegz` git filter and unpacked them. Run it once, right after cloning and from
> inside the clone: it checks out all files again, so uncommitted changes are lost.

```bash
cd ~/ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash # humble or jazzy
rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install --packages-select kuka_extra_descriptions
source install/setup.bash
ros2 launch kuka_extra_descriptions view_robot.launch.py description_file:=kr_10_r1420.urdf.xacro
```

RViz opens, with a window that has one slider per joint.

| Launch argument | Default | Meaning |
|---|---|---|
| `description_file` | `kr_10_r1420.urdf.xacro` | Name from the [model list](#models) plus `.urdf.xacro` |
| `prefix` | empty | Prefix for all link and joint names |

## Use a robot in your own xacro

```xml
<xacro:include filename="$(find kuka_extra_descriptions)/urdf/kr_10_r1420_macro.xacro"/>

<link name="world"/>
<xacro:kr_10_r1420 prefix="left_" parent="world">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:kr_10_r1420>
```

Attach tools to `<prefix>tool0`, here `left_tool0`. Add `<exec_depend>kuka_extra_descriptions</exec_depend>` to your
`package.xml`.

## Joint directions

Joints turn the way the robot controller counts them:

| Joint | Positive direction |
|---|---|
| `joint_1` | Turns the arm clockwise, seen from above |
| `joint_2`, `joint_3` | Lower the arm |
| `joint_5` | Lowers the tool |

The seven-axis LBR iiwa differs: `joint_1` turns the other way, `joint_2` lowers the arm, `joint_4` raises the forearm
and `joint_6` lowers the tool.

## Models

Seven come from ROS-Industrial. The other seven come from the repository of KUKA and are corrected here.
[THIRD_PARTY.md](THIRD_PARTY.md#changes) lists the corrections.

| Robot | Name | Joints |
|---|---|--:|
| KUKA KR 10 R1100 sixx | `kr_10_r1100_sixx` | 6 |
| KUKA KR 10 R1420 | `kr_10_r1420` | 6 |
| KUKA KR 120 R2500 pro | `kr_120_r2500_pro` | 6 |
| KUKA KR 150-2 | `kr_150_2` | 6 |
| KUKA KR 150 R3100-2 | `kr_150_r3100_2` | 6 |
| KUKA KR 16-2 | `kr_16_2` | 6 |
| KUKA KR 16 R2010-2 | `kr_16_r2010_2` | 6 |
| KUKA KR 210 R2700-2 | `kr_210_r2700_2` | 6 |
| KUKA KR 210 R3100 ultra | `kr_210_r3100_ultra` | 6 |
| KUKA KR 240 R2900-2 | `kr_240_r2900_2` | 6 |
| KUKA KR 30 R2100 | `kr_30_r2100` | 6 |
| KUKA KR 3 R540 | `kr_3_r540` | 6 |
| KUKA KR 5 arc | `kr_5_arc` | 6 |
| KUKA LBR iiwa 14 R820 | `lbr_iiwa_14_r820` | 7 |

## Layout

| Path | Contents |
|---|---|
| `urdf/<model>.urdf.xacro` | Complete robot, fixed to `world` |
| `urdf/<model>_macro.xacro` | Macro to include in another xacro |
| `config/<model>/joint_limits.yaml` | Joint limits in radians and rad/s |
| `meshes/<model>/visual/` | Coloured COLLADA meshes, in millimetres |
| `meshes/<model>/collision/` | Convex STL meshes, in millimetres |
| `launch/`, `rviz/` | Launch file and RViz settings |
| `catalog.yaml`, `images/` | Name, payload, reach and picture of every model, for the [assistant](#related-projects) |
| `LICENSES/` | Texts of the licenses of the models |
| `scripts/` | Git filter setup |
| `test/` | Test of the joint directions |

## Limitations

- **Collision meshes are convex hulls.** They are a little larger than the links, and close hollows.
- **No inertial data.** The models suit visualization and kinematics, not dynamics simulation.

## Contributing

CI runs the checks of the [Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant)
on every pull request. To run them yourself, build the package, clone the assistant next to it and run from `~/ros2_ws`:

```bash
git clone https://github.com/sshaizkhan/robot-description-setup-assistant.git ~/rdsa
~/rdsa/tools/robot_check/check.sh src/kuka_robot_descriptions 25
```

- **Only robots that KUKA's own repository lacks belong here.** Remove one when it appears there.
- **A new model needs an open license.** Add its source, authors and license to [THIRD_PARTY.md](THIRD_PARTY.md). Models
  taken from simulation software, or CAD files from the manufacturer without written permission, cannot be accepted.
- Commit meshes only from a clone in which `scripts/setup-git-filters.sh` has run, so that git stores them compressed. Run
  it before you change any file.
- Keep the committed files below 25 MB in total and 5 MB each. Git keeps every version of a mesh, so simplify it before
  the first commit. The check looks at the last commit.
- A new robot also needs a row in the [model list](#models), an entry in `catalog.yaml` and a picture in `images/`.
  The [format of the catalog](https://github.com/sshaizkhan/robot-description-setup-assistant/blob/master/docs/catalog.md)
  is documented in the assistant. A test compares all three with the files.

## Related projects

[Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant) shows these robots in
the browser, in 3D, together with those of other brands. It takes most robots from the packages of their makers:

| Brand | Packages |
|---|---|
| ABB | [abb_robot_descriptions](https://github.com/sshaizkhan/abb_robot_descriptions), which works like this one |
| FANUC | [fanuc_description](https://github.com/FANUC-CORPORATION/fanuc_description), by FANUC |
| KUKA | [kuka_robot_descriptions](https://github.com/kroshu/kuka_robot_descriptions), by KUKA, and this one |
| Yaskawa Motoman | [motoman_ros2_support_packages](https://github.com/Yaskawa-Global/motoman_ros2_support_packages), by Yaskawa |

## License

The models were converted from [kroshu/kuka_robot_descriptions](https://github.com/kroshu/kuka_robot_descriptions) and [ros-industrial/kuka_experimental](https://github.com/ros-industrial/kuka_experimental)
and keep the license of their source, [Apache License 2.0](LICENSES/Apache-2.0.txt) or [BSD 3-Clause License](LICENSES/BSD-3-Clause.txt). [THIRD_PARTY.md](THIRD_PARTY.md)
lists it for every model, with the authors and the changes made here. This package's own files are under the
[BSD 3-Clause License](LICENSE).

KUKA product names are trademarks of their owner.
This project is not affiliated with or endorsed by KUKA.
