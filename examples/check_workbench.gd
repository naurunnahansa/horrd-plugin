extends SceneTree

# Sweep from both ends so a nearer leg can't hide the other leg.
const PATHS := [
	[0, 10, 180, "", ""],
	[0, 10, 220, "Shelf", "Shelf"],
	[0, 310, 250, "", ""],
	[0, 310, 300, "UpperRails", "UpperRails"],
	[627, 10, 180, "RightRear", "RightFront"],
]

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() > 0:
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(args[0], state) != OK:
			push_error("Could not open workbench GLB")
			quit(1)
			return
		var model := doc.generate_scene(state)
		if model == null:
			quit(1)
			return
		root.add_child(model)
		var parts := model.find_children("*", "MeshInstance3D", true, false)
		print("Workbench mesh instances: ", parts.size())
		if parts.size() != 93:
			push_error("Expected 93 mesh instances in this workbench revision")
			quit(1)
			return
	var bench := preload("res://workbench-collision.tscn").instantiate()
	root.add_child(bench)
	var probe := CharacterBody3D.new()
	var collider := CollisionShape3D.new()
	var box := BoxShape3D.new()
	collider.shape = box
	probe.add_child(collider)
	probe.position = Vector3(0, 2, 0)
	root.add_child(probe)
	await physics_frame
	var failures := 0
	for row in PATHS:
		var height: float = row[2] / 1000.0
		box.size = Vector3(0.18, height, 0.18)
		await physics_frame
		for side in [-1, 1]:
			var start := Vector3(row[0] / 1000.0, row[1] / 1000.0 + height / 2, side)
			var hit := KinematicCollision3D.new()
			var actual := ""
			if probe.test_move(Transform3D(Basis.IDENTITY, start), Vector3(0, 0, -2 * side), hit):
				actual = str(hit.get_collider_shape().name)
			var expected: String = row[3 if side == -1 else 4]
			print(start, " -> ", actual if actual else "clear")
			if actual != expected:
				push_error("Expected '%s', got '%s'" % [expected, actual])
				failures += 1
	print("10 sweeps, %d failures" % failures)
	quit(1 if failures else 0)
