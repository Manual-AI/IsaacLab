# Copyright (c) 2022-2026, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Compatibility exports for the shared USD authoring API."""

from isaaclab.sim.schemas.physx_schemas import (
    _tune_tendon_schema as _tune_tendon_schema,
)
from isaaclab.sim.schemas.physx_schemas import (
    apply_physx_joint as apply_physx_joint,
)
from isaaclab.sim.schemas.physx_schemas import (
    define_deformable_body_properties as define_deformable_body_properties,
)
from isaaclab.sim.schemas.physx_schemas import (
    modify_deformable_body_properties as modify_deformable_body_properties,
)

__all__ = ["apply_physx_joint", "define_deformable_body_properties", "modify_deformable_body_properties"]
