import open3d as o3d

pcd = o3d.io.read_point_cloud(o3d.data.PCDPointCloud().path)

print(pcd)

o3d.visualization.draw_geometries([pcd])

