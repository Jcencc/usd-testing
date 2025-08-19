# -*- coding: utf-8 -*-
# Jcen

# 一、基础标量类型（Scalar Types）
# 基础数值和文本类型，类似编程语言中的基本数据类型：
# Bool：布尔值（True/False）
# Int：32 位整数
# Int64：64 位整数
# UInt：32 位无符号整数
# UInt64：64 位无符号整数
# Float：32 位浮点数
# Double：64 位浮点数
# Half：16 位浮点数（半精度）
# String：字符串
# Token：符号化字符串（用于枚举或标识，比普通字符串更高效）
# Asset：资源路径（指向外部文件，如纹理、模型）
# Matrix4d：4x4 双精度矩阵
# 二、向量类型（Vector Types）
# 多维数值向量，用于表示位置、方向、颜色等：
# 2D 向量：
# Int2：2 个整数组成的向量（(x, y)）
# UInt2：2 个无符号整数组成的向量
# Float2：2 个浮点数组成的向量
# Double2：2 个双精度数组成的向量
# 3D 向量：
# Int3：3 个整数组成的向量（(x, y, z)）
# UInt3：3 个无符号整数组成的向量
# Float3：3 个浮点数组成的向量
# Double3：3 个双精度数组成的向量
# 4D 向量：
# Int4：4 个整数组成的向量（(x, y, z, w)）
# UInt4：4 个无符号整数组成的向量
# Float4：4 个浮点数组成的向量
# Double4：4 个双精度数组成的向量
# 三、颜色类型（Color Types）
# 专为颜色表示设计的类型，包含不同通道和精度：
# Color3f：3 通道浮点数颜色（RGB，每个通道 0.0~1.0）
# Color3d：3 通道双精度颜色
# Color4f：4 通道浮点数颜色（RGBA）
# Color4d：4 通道双精度颜色
# HdColor：Hydra 渲染器专用颜色类型
# 四、数组类型（Array Types）
# 相同类型元素的集合：
# 基础类型数组：IntArray、FloatArray、StringArray、TokenArray 等（在基础类型后加 Array）
# 向量类型数组：Float3Array、Double2Array 等（在向量类型后加 Array）
# 示例：FloatArray 表示浮点数数组，Color3fArray 表示颜色数组
# 五、矩阵类型（Matrix Types）
# 用于变换、投影等的矩阵：
# Matrix3d：3x3 双精度矩阵（常用于 2D 变换或旋转）
# Matrix4d：4x4 双精度矩阵（常用于 3D 空间变换）
# 六、几何与空间类型（Geometry/Space Types）
# 三维场景特有的空间和几何描述类型：
# Point3f：3D 点（位置，浮点数）
# Point3d：3D 点（双精度）
# Vector3f：3D 向量（方向 / 位移，浮点数）
# Vector3d：3D 向量（双精度）
# Normal3f：3D 法向量（垂直于表面的方向）
# Normal3d：3D 法向量（双精度）
# Tangent3f：3D 切向量（沿表面的方向）
# Tangent3d：3D 切向量（双精度）
# TexCoord2f：2D 纹理坐标（UV 坐标）
# TexCoord2d：2D 纹理坐标（双精度）
# 七、时间与动画类型（Time/Animation Types）
# 用于动画关键帧和时间控制：
# TimeCode：时间码（动画帧的时间戳）
# Frame：帧编号（整数，如动画的第 1 帧、第 2 帧）
# 八、其他专用类型
# Quath：四元数（16 位浮点数，用于紧凑表示旋转）
# Quatf：四元数（32 位浮点数）
# Quatd：四元数（64 位浮点数）
# BBox3d：3D 包围盒（轴对齐边界框）
# Half4：4 通道 16 位浮点数（常用于高效存储颜色或向量）

from pxr import Sdf, Usd

# 设置 prim
# 创建舞台
stage = Usd.Stage.Open("compatible_metadata_example.usda")

print("创建的舞台对象:", stage)

# 定义根节点Prim
root_prim = stage.DefinePrim("/Root", "Xform")
print("定义的根节点路径:", root_prim.GetPath())

# 设置为默认Prim
stage.SetDefaultPrim(root_prim)

# 1. 添加USD预定义的标准元数据
root_prim.SetMetadata("comment", "这是根变换节点")  # 注释信息
root_prim.SetMetadata("hidden", False)  # 是否隐藏
root_prim.SetMetadata("instanceable", False)  # 是否可实例化

# 2. 使用customData存储自定义信息（无需注册）
custom_data = {
    "creator": "John Doe",
    "creationDate": "2023-10-05",
    "version": 1.0,
    "department": "3D Animation"
}

# 将自定义数据设置到Prim的customData中
root_prim.SetCustomData(custom_data)

# 验证数据是否设置成功
print("\n已设置的标准元数据:")
print("注释:", root_prim.GetMetadata("comment"))
print("是否隐藏:", root_prim.GetMetadata("hidden"))

print("\n已设置的自定义数据:")
retrieved_data = root_prim.GetCustomData()
for key, value in retrieved_data.items():
    print(f"{key}: {value}")

# 保存文件
stage.Save()
print("\nUSD文件已保存，自定义数据已添加")


from pxr import Usd, Sdf
import copy

# 创建舞台并初始化基础结构
stage = Usd.Stage.CreateNew("usd_path_operations.usda")
root = stage.DefinePrim("/Root", "Xform")
stage.SetDefaultPrim(root)

# ------------------------------
# 1. 增加（Create）：通过路径创建新元素
# ------------------------------
# 创建子Prim（类似JSON中的嵌套对象）
geo_prim = stage.DefinePrim("/Root/Geometry", "Xform")
cube_prim = stage.DefinePrim("/Root/Geometry/Cube", "Cube")

# 为Prim添加属性（类似JSON中的键值对）
cube_prim.CreateAttribute("size", Sdf.ValueTypeNames.Float, False).Set(2.0)
cube_prim.CreateAttribute("color", Sdf.ValueTypeNames.Color3f, False).Set((1.0, 0.5, 0.3))
# 创建一个3D点属性
cube_prim.CreateAttribute("positions", Sdf.ValueTypeNames.Point3f, False).Set((10.0, 20.0, 30.0))

# 1. 创建普通值属性（存储具体值）
size_attr = cube_prim.CreateAttribute("size", Sdf.ValueTypeNames.Float, False)
size_attr.Set(2.0)  # 直接设置值
print(size_attr.Get())  # 输出：2.0

# 2. 创建连接属性（不存储值，而是指向其他属性）
other_attr = geo_prim.CreateAttribute("other_size", Sdf.ValueTypeNames.Float, False)
other_attr.Set(3.0, 1)

# 创建连接属性，并连接到 other_attr
conn_attr = cube_prim.CreateAttribute("linked_size", Sdf.ValueTypeNames.Float, True)
# 正确的连接方法：使用SetConnections()，参数是属性路径的列表
conn_attr.SetConnections([other_attr.GetPath()])
print(conn_attr.Get())  # 输出：3.0（实际取的是 other_attr 的值）

print("创建后的数据结构:")
print(stage.ExportToString())  # 打印当前USD场景内容

# ------------------------------
# 2. 查询（Read）：通过路径获取元素
# ------------------------------
# 通过路径获取Prim
found_cube = stage.GetPrimAtPath("/Root/Geometry/Cube")
if found_cube.IsValid():
    print(f"\n查询到Prim: {found_cube.GetPath()}")

    # 通过路径获取属性值
    size_attr = found_cube.GetAttribute("size")
    print(f"Cube尺寸: {size_attr.Get()}")
    print(f"Cube颜色: {found_cube.GetAttribute('color').Get()}")

# ------------------------------
# 3. 修改（Update）：通过路径更新元素
# ------------------------------
# 修改属性值
found_cube.GetAttribute("size").Set(3.0)
found_cube.GetAttribute("color").Set((0.2, 0.8, 0.3))

# 为现有Prim添加元数据
found_cube.SetMetadata("comment", "修改后的立方体")

print("\n修改后的Cube属性:")
print(f"新尺寸: {found_cube.GetAttribute('size').Get()}")
print(f"新颜色: {found_cube.GetAttribute('color').Get()}")

# ------------------------------
# 4. 删除（Delete）：通过路径删除元素
# ------------------------------
# 删除属性
color_attr_path = Sdf.Path("/Root/Geometry/Cube.size")
if stage.GetAttributeAtPath(color_attr_path).IsValid():
    stage.RemovePrim(color_attr_path)  # 通过舞台删除属性路径
    print("已通过路径删除size属性")


print("\n删除后的结构:")
print(stage.ExportToString())

# 保存文件
stage.Save()



from pxr import Usd, Sdf, UsdGeom

# 创建舞台
stage = Usd.Stage.CreateNew("prim_metadata_example.usda")
root = stage.DefinePrim("/Root", "Xform")
stage.SetDefaultPrim(root)

# 创建Cube Prim
cube_prim = UsdGeom.Cube.Define(stage, "/Root/Cube")
prim = cube_prim.GetPrim()  # 获取Prim对象，用于设置元数据


# ------------------------------
# 设置Prim的元数据（括号内的内容）
# ------------------------------
# 1. 标准元数据（USD预定义，无需注册）
prim.SetMetadata("comment", "修改后的立方体")  # 注释信息
prim.SetMetadata("hidden", False)  # 是否隐藏（布尔值）
prim.SetMetadata("instanceable", False)  # 是否可实例化
prim.SetMetadata("active", True)  # 是否激活

# 2. 自定义元数据（通过customData存储，避免注册问题）
# 如果直接SetMetadata自定义键失败，使用customData
custom_metadata = {
    "creator": "Designer",
    "version": 2.1,
    "department": "Modeling"
}
prim.SetCustomData(custom_metadata)


# ------------------------------
# 验证元数据设置
# ------------------------------
print("Prim元数据（括号内内容）:")
print(f"comment: {prim.GetMetadata('comment')}")
print(f"hidden: {prim.GetMetadata('hidden')}")
print(f"自定义元数据（creator）: {prim.GetCustomData().get('creator')}")


# 保存文件
stage.Save()
print("\nUSD文件已保存，元数据已写入Prim的括号内")



