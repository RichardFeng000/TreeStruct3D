import bpy
import math
from mathutils import Matrix, Vector

PART_PARAMS = {
    "boxy_base_frame": {"scale": 1.0, "width": 1.0, "fault": False},
    "raised_armrest_pair": {"scale": 1.0},
    "seat_cushion": {"scale": 1.0},
    "reclined_backrest": {"scale": 1.0},
    "front_ottoman": {"scale": 1.0},
}

for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj, do_unlink=True)

def pscale(part_id):
    return max(0.15, float(PART_PARAMS[part_id].get("scale", 1.0)))

def append_box(verts, faces, xmin, xmax, ymin, ymax, zmin, zmax):
    base = len(verts)
    corners = [
        (xmin, ymin, zmin), (xmax, ymin, zmin), (xmax, ymax, zmin), (xmin, ymax, zmin),
        (xmin, ymin, zmax), (xmax, ymin, zmax), (xmax, ymax, zmax), (xmin, ymax, zmax),
    ]
    verts.extend(corners)
    face_defs = {
        "bottom": [0, 3, 2, 1],
        "top": [4, 5, 6, 7],
        "front": [0, 1, 5, 4],
        "back": [3, 7, 6, 2],
        "right": [1, 2, 6, 5],
        "left": [0, 4, 7, 3],
    }
    centers = {}
    for key, local_ids in face_defs.items():
        pts = [Vector(corners[i]) for i in local_ids]
        c = sum(pts, Vector()) / 4.0
        ci = len(verts)
        verts.append(tuple(c))
        centers[key] = tuple(c)
        ids = [base + i for i in local_ids]
        faces.extend([[ids[0], ids[1], ci], [ids[1], ids[2], ci], [ids[2], ids[3], ci], [ids[3], ids[0], ci]])
    return centers

def append_oriented_box(verts, faces, bottom_center, x_axis, thickness_axis, height_axis, width, thickness, height):
    bc = Vector(bottom_center)
    xv = Vector(x_axis).normalized() * (width * 0.5)
    tv = Vector(thickness_axis).normalized() * (thickness * 0.5)
    hv = Vector(height_axis).normalized() * height
    base = len(verts)
    corners_v = [
        bc - xv - tv, bc + xv - tv, bc + xv + tv, bc - xv + tv,
        bc - xv - tv + hv, bc + xv - tv + hv, bc + xv + tv + hv, bc - xv + tv + hv,
    ]
    verts.extend([tuple(v) for v in corners_v])
    face_defs = {
        "bottom": [0, 3, 2, 1],
        "top": [4, 5, 6, 7],
        "front": [0, 1, 5, 4],
        "back": [3, 7, 6, 2],
        "right": [1, 2, 6, 5],
        "left": [0, 4, 7, 3],
    }
    centers = {}
    for key, local_ids in face_defs.items():
        pts = [corners_v[i] for i in local_ids]
        c = sum(pts, Vector()) / 4.0
        ci = len(verts)
        verts.append(tuple(c))
        centers[key] = tuple(c)
        ids = [base + i for i in local_ids]
        faces.extend([[ids[0], ids[1], ci], [ids[1], ids[2], ci], [ids[2], ids[3], ci], [ids[3], ids[0], ci]])
    return centers

mat = bpy.data.materials.new("plain_warm_taupe_upholstery")
mat.diffuse_color = (0.54, 0.50, 0.45, 1.0)

def make_obj(name, verts, faces, bevel_width, bevel_segments):
    mesh = bpy.data.meshes.new(name + "_mesh")
    mesh.from_pydata([tuple(v) for v in verts], [], faces)
    mesh.update(calc_edges=True)
    for poly in mesh.polygons:
        poly.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj["stage7_part_id"] = name
    obj.data.materials.append(mat)
    bev = obj.modifiers.new("soft_upholstered_edge_rounding", "BEVEL")
    bev.width = bevel_width
    bev.segments = bevel_segments
    bev.profile = 0.5
    try:
        bev.limit_method = "ANGLE"
        bev.angle_limit = math.radians(20.0)
        bev.harden_normals = True
    except Exception:
        pass
    try:
        obj.modifiers.new("weighted_padded_normals", "WEIGHTED_NORMAL")
    except Exception:
        pass
    return obj

def anchor_is_mesh_vertex(obj, co):
    vco = Vector(co)
    return any((v.co - vco).length <= 1e-7 for v in obj.data.vertices)

def build_boxy_base_frame():
    s = pscale("boxy_base_frame")
    W = 4.40 * s * float(PART_PARAMS["boxy_base_frame"].get("width", 1.0))
    D = 3.50 * s
    lower_h = 0.66 * s
    side_w = 0.70 * s
    side_margin = 0.12 * s
    side_top = 0.80 * s
    side_ymin = -D * 0.5 + 0.22 * s
    side_ymax = D * 0.5 - 0.28 * s
    right_xmax = W * 0.5 - side_margin
    right_xmin = right_xmax - side_w
    left_xmin = -right_xmax
    left_xmax = -right_xmin
    verts, faces = [], []

    lower = append_box(verts, faces, -W * 0.5, W * 0.5, -D * 0.5, D * 0.5, 0.0, lower_h)
    right = append_box(verts, faces, right_xmin, right_xmax, side_ymin, side_ymax, lower_h, side_top)
    left = append_box(verts, faces, left_xmin, left_xmax, side_ymin, side_ymax, lower_h, side_top)

    lip_xmin = left_xmax + 0.09 * s
    lip_xmax = right_xmin - 0.09 * s
    append_box(verts, faces, lip_xmin, lip_xmax, -D * 0.5, -D * 0.5 + 0.45 * s, lower_h, lower_h + 0.08 * s)

    rear_ymin = D * 0.5 - 0.63 * s
    rear_ymax = D * 0.5 - 0.23 * s
    rear = append_box(verts, faces, -W * 0.5 + 0.34 * s, W * 0.5 - 0.34 * s, rear_ymin, rear_ymax, lower_h, lower_h + 0.18 * s)

    obj = make_obj("boxy_base_frame", verts, faces, 0.055 * s, 8)
    anchors = {
        "seat_deck": lower["top"],
        "front_face": lower["front"],
        "arm_pos": right["top"],
        "arm_neg": left["top"],
        "back_band": rear["top"],
    }
    for co in anchors.values():
        assert anchor_is_mesh_vertex(obj, co)
    refs = {
        "side_ymin": side_ymin,
        "side_ymax": side_ymax,
        "base_scale": s,
    }
    return obj, anchors, refs

def build_raised_armrest_pair(base_anchors, refs):
    bs = refs["base_scale"]
    s = pscale("raised_armrest_pair")
    verts, faces = [], []
    arm_w = 0.70 * bs * (0.72 + 0.28 * s)
    arm_h = 0.96 * bs * (0.78 + 0.22 * s)
    ymin = refs["side_ymin"]
    ymax = refs["side_ymax"]
    anchors = {}
    for key in ("arm_neg", "arm_pos"):
        c = Vector(base_anchors[key])
        centers = append_box(
            verts, faces,
            c.x - arm_w * 0.5, c.x + arm_w * 0.5,
            ymin, ymax,
            c.z, c.z + arm_h
        )
        anchors[key] = centers["bottom"]
    obj = make_obj("raised_armrest_pair", verts, faces, 0.12 * bs * min(1.25, max(0.75, s)), 10)
    for co in anchors.values():
        assert anchor_is_mesh_vertex(obj, co)
    return obj, anchors

def build_seat_cushion(base_anchors, refs):
    bs = refs["base_scale"]
    s = pscale("seat_cushion")
    c = Vector(base_anchors["seat_deck"])
    width = 2.56 * bs * float(PART_PARAMS["boxy_base_frame"].get("width", 1.0)) * (0.88 + 0.12 * s)
    depth = 2.54 * bs * (0.90 + 0.10 * s)
    height = 0.40 * bs * (0.82 + 0.18 * s)
    verts, faces = [], []
    main = append_box(verts, faces, c.x - width * 0.5, c.x + width * 0.5, c.y - depth * 0.5, c.y + depth * 0.5, c.z, c.z + height)
    obj = make_obj("seat_cushion", verts, faces, 0.15 * bs * min(1.3, max(0.8, s)), 12)
    anchors = {"underside": main["bottom"]}
    assert anchor_is_mesh_vertex(obj, anchors["underside"])
    return obj, anchors

def build_reclined_backrest(base_anchors, refs):
    bs = refs["base_scale"]
    s = pscale("reclined_backrest")
    anchor = Vector(base_anchors["back_band"])
    angle = math.radians(12.0)
    height_axis = Vector((0.0, math.sin(angle), math.cos(angle)))
    thickness_axis = Vector((0.0, math.cos(angle), -math.sin(angle)))
    width = 3.78 * bs * float(PART_PARAMS["boxy_base_frame"].get("width", 1.0)) * (0.88 + 0.12 * s)
    thickness = 0.48 * bs * (0.82 + 0.18 * s)
    height = 2.05 * bs * (0.82 + 0.18 * s)
    verts, faces = [], []
    panel = append_oriented_box(verts, faces, anchor, (1.0, 0.0, 0.0), thickness_axis, height_axis, width, thickness, height)

    lower_pad_center = anchor + height_axis.normalized() * (0.18 * bs) - thickness_axis.normalized() * (0.255 * bs)
    append_oriented_box(
        verts, faces,
        lower_pad_center,
        (1.0, 0.0, 0.0),
        thickness_axis,
        height_axis,
        width * 0.92,
        0.10 * bs,
        0.22 * bs
    )

    obj = make_obj("reclined_backrest", verts, faces, 0.13 * bs * min(1.25, max(0.8, s)), 11)
    anchors = {"lower_edge": panel["bottom"]}
    assert anchor_is_mesh_vertex(obj, anchors["lower_edge"])
    return obj, anchors

def build_front_ottoman(base_anchors, refs):
    bs = refs["base_scale"]
    s = pscale("front_ottoman")
    a = Vector(base_anchors["front_face"])
    height = a.z * 2.0
    width = 3.18 * bs * float(PART_PARAMS["boxy_base_frame"].get("width", 1.0)) * (0.84 + 0.16 * s)
    length = 1.74 * bs * (0.78 + 0.22 * s)
    verts, faces = [], []
    main = append_box(verts, faces, -width * 0.5, width * 0.5, a.y - length, a.y, 0.0, height)
    obj = make_obj("front_ottoman", verts, faces, 0.14 * bs * min(1.3, max(0.8, s)), 12)
    anchors = {"rear_face": main["back"]}
    assert anchor_is_mesh_vertex(obj, anchors["rear_face"])
    return obj, anchors

def local_anchor_world(obj, local_anchor):
    return obj.matrix_world @ Vector(local_anchor)

def attach_child_to_parent_at_shared_anchor(parent_obj, child_obj, parent_anchor_local, child_anchor_local):
    parent_anchor_world = local_anchor_world(parent_obj, parent_anchor_local)
    child_anchor_world = local_anchor_world(child_obj, child_anchor_local)
    correction = parent_anchor_world - child_anchor_world
    child_obj.matrix_world = Matrix.Translation(correction) @ child_obj.matrix_world
    aligned_child_world = child_obj.matrix_world.copy()
    child_obj.parent = parent_obj
    child_obj.matrix_world = aligned_child_world
    child_anchor_world = local_anchor_world(child_obj, child_anchor_local)
    assert (parent_anchor_world - child_anchor_world).length <= 1e-5

base_obj, base_anchors, base_refs = build_boxy_base_frame()
arm_obj, arm_anchors = build_raised_armrest_pair(base_anchors, base_refs)
seat_obj, seat_anchors = build_seat_cushion(base_anchors, base_refs)
back_obj, back_anchors = build_reclined_backrest(base_anchors, base_refs)
ottoman_obj, ottoman_anchors = build_front_ottoman(base_anchors, base_refs)

attach_child_to_parent_at_shared_anchor(base_obj, arm_obj, base_anchors["arm_neg"], arm_anchors["arm_neg"])
attach_child_to_parent_at_shared_anchor(base_obj, arm_obj, base_anchors["arm_pos"], arm_anchors["arm_pos"])
attach_child_to_parent_at_shared_anchor(base_obj, seat_obj, base_anchors["seat_deck"], seat_anchors["underside"])
attach_child_to_parent_at_shared_anchor(base_obj, back_obj, base_anchors["back_band"], back_anchors["lower_edge"])
attach_child_to_parent_at_shared_anchor(base_obj, ottoman_obj, base_anchors["front_face"], ottoman_anchors["rear_face"])

bpy.context.view_layer.update()

# Course Alpha adaptation: controlled negative example, after normal placement.
if PART_PARAMS["boxy_base_frame"].get("fault", False):
    seat_obj.matrix_world = Matrix.Translation(Vector((0, 0, 0.65))) @ seat_obj.matrix_world
    bpy.context.view_layer.update()
