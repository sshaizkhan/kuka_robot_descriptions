# Where the models come from

Every robot in this package was converted from an openly licensed ROS package. The table says which one,
who made it and under which license. Copyright belongs to the authors.

No model or mesh comes from a source without such a license.

- <https://github.com/kroshu/kuka_robot_descriptions>, commit `d2fa437`: Copyright 2025 KUKA Hungaria Kft.
- <https://github.com/ros-industrial/kuka_experimental>, commit `8d9292b`

| Model | Source package | Authors | License |
|---|---|---|---|
| `kr_10_r1100_sixx` | [`kuka_kr10_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr10_support) | Thibault Brevet (AATB GmbH), Christopher Schindlbeck (University of Hanover), Simon Schmeisser (Optonic GmbH) | BSD-3-Clause |
| `kr_10_r1420` | [`kuka_kr10_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr10_support) | Thibault Brevet (AATB GmbH), Christopher Schindlbeck (University of Hanover), Simon Schmeisser (Optonic GmbH) | BSD-3-Clause |
| `kr_120_r2500_pro` | [`kuka_kr120_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr120_support) | Lars Tingelstad | BSD-3-Clause |
| `kr_150_2` | [`kuka_kr150_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr150_support) | Dennis Hartmann | BSD-3-Clause |
| `kr_150_r3100_2` | [`kuka_quantec_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_quantec_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_16_2` | [`kuka_kr16_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr16_support) | Lars Tingelstad | BSD-3-Clause |
| `kr_16_r2010_2` | [`kuka_cybertech_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_cybertech_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_210_r2700_2` | [`kuka_quantec_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_quantec_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_210_r3100_ultra` | [`kuka_quantec_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_quantec_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_240_r2900_2` | [`kuka_quantec_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_quantec_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_30_r2100` | [`kuka_iontec_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_iontec_support) | KUKA Hungaria Kft. | Apache-2.0 |
| `kr_3_r540` | [`kuka_kr3_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr3_support) | Brett Hemes (3M) | BSD-3-Clause |
| `kr_5_arc` | [`kuka_kr5_support`](https://github.com/ros-industrial/kuka_experimental/tree/8d9292b/kuka_kr5_support) | Denis Štogl | BSD-3-Clause |
| `lbr_iiwa_14_r820` | [`kuka_lbr_iiwa_support`](https://github.com/kroshu/kuka_robot_descriptions/tree/d2fa437/kuka_lbr_iiwa_support) | KUKA Hungaria Kft. | Apache-2.0 |

License texts: [Apache License 2.0](LICENSES/Apache-2.0.txt), [BSD 3-Clause License](LICENSES/BSD-3-Clause.txt).

## Changes

Made to all models:

- Links and joints have the names of this package, and the xacro files were written anew.
- Visual meshes were simplified and are stored in one format, in millimetres.
- Collision meshes were replaced by convex hulls of the visual meshes.

Corrected, because the source was wrong or differed from the other models:

- Joint limits of `kr_120_r2500_pro`: `joint_2` and `joint_3` have the ranges of the data sheet.
- `joint_1` of `kr_210_r3100_ultra` turns the same way as on the other KUKA arms.
- `tool0` of `lbr_iiwa_14_r820` is on the plain flange, 1306 mm above the floor. The source had it 26 mm further out, where a media flange ends.
- A blue disc under the base of `kr_150_r3100_2` and `kr_240_r2900_2`, and splinters two meters away from the flange of `kr_30_r2100`, are left out.
- `kr_16_r2010_2` and `kr_210_r2700_2` have the colors of the other KUKA arms. The source has them in plain gray.

Left out: `kr210l150`: its meshes come out of a SketchUp drawing, and it is not clear who made that.
