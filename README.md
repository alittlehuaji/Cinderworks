# Cinderworks | 余烬工坊

**WIP（开发中）** - 本整合包目前仍处于开发阶段，内容可能会随时更改，不建议用于正式游玩

火焰退去之后，余烬仍在暗处发红。这里没有等待被发现的繁荣：从第一根传动轴、第一台压块机开始，让齿轮、锅炉与铁路重新转动起来

**Cinderworks** 是一个以 [Create](https://modrinth.com/mod/create) 为核心，并结合 Applied Energistics 2 与 Mekanism 的 Minecraft 整合包。它围绕机械动力、工业生产、物流仓储与自动化展开，同时保留适合长期生存和多人协作的探索、建造与生活内容

## 基本信息

本项目基于 Minecraft 1.21.1与 NeoForge 21.1.238，使用 [Packwiz](https://packwiz.infra.link/) 作为管理工具

## 安装

### 使用 Modrinth 启动器

1. 下载本项目发布的 `.mrpack` 文件
2. 在 Modrinth App 中选择导入整合包，并选择该文件
3. 完成下载后启动实例

### 使用其他启动器

使用支持 Modrinth 整合包导入的启动器导入 `.mrpack`。请使用 Java 21，并保持 Minecraft 和 NeoForge 版本与上表一致

## 本地维护与导出

本仓库由 Packwiz 管理。安装 Python 3.11+ 和 Packwiz 后，在仓库根目录执行：

```sh
# 将元数据变更写入索引
packwiz refresh

# 导出供启动器导入的 Modrinth 整合包
python3 tools/pack.py build
```

模组的元数据保存在 `mods/*.pw.toml`，而 `pack.toml` 和 `index.toml` 是整合包的版本与索引来源。请通过 Packwiz 添加、更新或移除模组，避免直接手改索引

详细信息请见 [Packwiz 文档](https://packwiz.infra.link)

## 主要模组

> WIP - 本整合包仍在开发中，模组列表可能随时更改

### 核心工业

#### Create 机械动力

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Create | 核心 | 以旋转动力与运动机构为基础的工业核心模组 | [modrinth.com/mod/create](https://modrinth.com/mod/create) |
| Create Crafts & Additions | 附属 | 为 Create 添加电力转换，连接电气化系统 | [modrinth.com/mod/createaddition](https://modrinth.com/mod/createaddition) |
| Steam 'n' Rails | 附属 | 添加多种轨道、信号臂、列车员与连挂组件（1.21.1 非官方移植） | [modrinth.com/mod/create-steam-n-rails-1.21.1](https://modrinth.com/mod/create-steam-n-rails-1.21.1) |
| Create Railways Navigator | 附属 | 提供铁路网络导航与实时调度信息 | [modrinth.com/mod/create-railways-navigator](https://modrinth.com/mod/create-railways-navigator) |
| Create: New Age | 附属 | 基于 Create 动力的电气化扩展，添加发电与用电机器 | [modrinth.com/mod/create-new-age](https://modrinth.com/mod/create-new-age) |
| Create: The Factory Must Grow | 附属 | 工厂主题扩展，添加重工业机器与石油加工流程 | [modrinth.com/mod/create-tfmg](https://modrinth.com/mod/create-tfmg) |
| Create: Enchantment Industry | 附属 | 将附魔与 Create 流水线集成，实现自动化附魔生产 | [modrinth.com/mod/create-enchantment-industry](https://modrinth.com/mod/create-enchantment-industry) |
| Create: Central Kitchen | 附属 | 使用 Create 机械自动化 Farmer's Delight 等模组的食物加工 | [modrinth.com/mod/create-central-kitchen](https://modrinth.com/mod/create-central-kitchen) |
| Create Slice & Dice | 附属 | 扩展 Farmer's Delight 的 Create 自动化流程 | [modrinth.com/mod/slice-and-dice](https://modrinth.com/mod/slice-and-dice) |
| Create: Diesel Generators | 附属 | 添加柴油引擎、工业组件与原油精炼流程 | [modrinth.com/mod/create-diesel-generators](https://modrinth.com/mod/create-diesel-generators) |
| Create: Copper & Zinc | 附属 | 加工 Asurine 与 Veridium，提供可再生的铜与锌来源 | [modrinth.com/mod/create-copper-zinc](https://modrinth.com/mod/create-copper-zinc) |
| Create Ore Excavation | 附属 | 使用旋转动力驱动机器开采资源 | [modrinth.com/mod/create-ore-excavation](https://modrinth.com/mod/create-ore-excavation) |
| Create: Additional Logistics | 附属 | 扩展 Create 的物流组件并调整部分物流行为 | [modrinth.com/mod/create-additional-logistics](https://modrinth.com/mod/create-additional-logistics) |
| Create: FluidLogistic | 附属 | 将流体运输接入 Create 物流系统 | [modrinth.com/mod/createfluidlogistic](https://modrinth.com/mod/createfluidlogistic) |
| Create Contraption Terminals | 附属 | 让 Tom's Simple Storage 终端访问 Create 动态结构的库存 | [modrinth.com/mod/create-contraption-terminals](https://modrinth.com/mod/create-contraption-terminals) |
| Create: SchematicChecker | 服务端 | 扫描并拦截蓝图中的恶意 NBT，防止刷物品、卡服与崩服 | [modrinth.com/mod/createschematicchecker](https://modrinth.com/mod/createschematicchecker) |
| Create: FastSchematicCannon | 附属 | 提升蓝图炮的放置速度并修正服务端延迟 | [modrinth.com/mod/create-fast-schematic-cannon](https://modrinth.com/mod/create-fast-schematic-cannon) |
| Create: Dreams & Desires | 附属 | 添加 Create 风格的功能与装饰内容 | [modrinth.com/mod/create-dreams-and-desires](https://modrinth.com/mod/create-dreams-and-desires) |
| Create: Bells & Whistles | 附属 | 添加 Create 风格的装饰与细节方块 | [modrinth.com/mod/bellsandwhistles](https://modrinth.com/mod/bellsandwhistles) |
| Create: Blocks & Bogies | 附属 | 添加多种尺寸与结构的列车转向架及样式配置界面 | [modrinth.com/mod/blocks-bogies](https://modrinth.com/mod/blocks-bogies) |
| Create: Interiors | 附属 | 提供 Create 主题的家具与室内装饰 | [modrinth.com/mod/interiors](https://modrinth.com/mod/interiors) |
| Create: Design n' Decor | 附属 | 添加工业风格建筑装饰方块 | [modrinth.com/mod/create-design-n-decor](https://modrinth.com/mod/create-design-n-decor) |
| Create: Framed | 附属 | 添加彩色或着色的框架玻璃、平铺玻璃及门类变体 | [modrinth.com/mod/create-framed](https://modrinth.com/mod/create-framed) |
| Create: Prismatic Shine | 附属 | 添加玻璃机壳、玻璃脚手架与发光机壳 | [modrinth.com/mod/create-prismatic-shine](https://modrinth.com/mod/create-prismatic-shine) |
| Create: Dragons Plus | 附属 | 添加批量染色、冻结、末地灌注、打磨与流体舱等功能 | [modrinth.com/mod/create-dragons-plus](https://modrinth.com/mod/create-dragons-plus) |
| CreateBetterFps | 优化 | 开启光影时优化 Create 的客户端渲染性能 | [modrinth.com/mod/createbetterfps](https://modrinth.com/mod/createbetterfps) |

#### Applied Energistics 2 应用能源

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Applied Energistics 2 | 核心 | ME 网络存储与自动化核心模组 | [modrinth.com/mod/ae2](https://modrinth.com/mod/ae2) |
| Applied Energistics 2 Wireless Terminals | 附属 | 为 AE2 添加多种无线终端，远程访问 ME 网络 | [modrinth.com/mod/applied-energistics-2-wireless-terminals](https://modrinth.com/mod/applied-energistics-2-wireless-terminals) |
| AdvancedAE | 附属 | 添加高级样板、量子合成与计算设备，以及多种便利功能 | [modrinth.com/mod/advancedae](https://modrinth.com/mod/advancedae) |
| GuideME | 依赖 | 通用指南书工具库，支持 Markdown 与实时 3D 场景 | [modrinth.com/mod/guideme](https://modrinth.com/mod/guideme) |

#### Mekanism 通用机械

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Mekanism | 核心 | 多阶段矿石处理、化工与能源的工业模组 | [modrinth.com/mod/mekanism](https://modrinth.com/mod/mekanism) |
| Mekanism Generators | 附属 | 添加多种发电机、裂变与聚变反应堆及涡轮 | [modrinth.com/mod/mekanism-generators](https://modrinth.com/mod/mekanism-generators) |
| Mekanism Additions | 附属 | 添加 Mekanism 额外方块与实体内容 | [modrinth.com/mod/mekanism-additions](https://modrinth.com/mod/mekanism-additions) |
| Mekanism Tools | 附属 | 添加 Mekanism 材料的工具与装备 | [modrinth.com/mod/mekanism-tools](https://modrinth.com/mod/mekanism-tools) |

---

### 存储与背包

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Storage Drawers | 内容 | 可交互的大容量抽屉式物品存储系统 | [modrinth.com/mod/storagedrawers](https://modrinth.com/mod/storagedrawers) |
| Tom's Simple Storage Mod | 内容 | 原版风格的简易存储网络，提供连接器及有线、无线终端 | [modrinth.com/mod/toms-storage](https://modrinth.com/mod/toms-storage) |
| Sophisticated Backpacks | 内容 | 可放置、染色与升级的多功能背包，支持过滤、拾取与补给等升级 | [modrinth.com/mod/sophisticated-backpacks](https://modrinth.com/mod/sophisticated-backpacks) |

---

### 生活与内容

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Farmer's Delight | 内容 | 扩展农业与烹饪系统，添加大量食材与食谱 | [modrinth.com/mod/farmers-delight](https://modrinth.com/mod/farmers-delight) |
| [Let's Do] Farm & Charm | 内容 | 添加进阶农业、谷物与水果，以及农家菜加工设备 | [modrinth.com/mod/lets-do-farm-charm](https://modrinth.com/mod/lets-do-farm-charm) |
| [Let's Do] Meadow | 内容 | 扩展草甸生物群系，添加两个子群系与奶酪制作流程 | [modrinth.com/mod/lets-do-meadow](https://modrinth.com/mod/lets-do-meadow) |
| [Let's Do] Vinery | 内容 | 添加葡萄酒酿造与葡萄园相关内容 | [modrinth.com/mod/lets-do-vinery](https://modrinth.com/mod/lets-do-vinery) |
| [Let's Do] Beachparty | 内容 | 添加沙滩家具、鸡尾酒、收音机、棕榈树与热带装饰 | [modrinth.com/mod/lets-do-beachparty](https://modrinth.com/mod/lets-do-beachparty) |
| Another Furniture | 内容 | 添加大量实用家具方块，适合室内建造 | [modrinth.com/mod/another-furniture](https://modrinth.com/mod/another-furniture) |
| Supplementaries | 内容 | 添加多种装饰性与功能性小物件 | [modrinth.com/mod/supplementaries](https://modrinth.com/mod/supplementaries) |
| FramedBlocks | 内容 | 可伪装外观的框架方块，适合建筑 | [modrinth.com/mod/framedblocks](https://modrinth.com/mod/framedblocks) |
| Naturalist | 内容 | 添加多种原版风格的野生动物 | [modrinth.com/mod/naturalist](https://modrinth.com/mod/naturalist) |
| Touhou Little Maid | 内容 | 添加可交互的东方风格女仆 NPC | [modrinth.com/mod/touhou-little-maid](https://modrinth.com/mod/touhou-little-maid) |
| MaidUseHandCrank | 附属 | 允许女仆 NPC 操作 Create 手摇曲柄 | [modrinth.com/mod/maidusehandcrank](https://modrinth.com/mod/maidusehandcrank) |
| Easy Villagers | 内容 | 允许拾取村民，并提供交易、繁殖、铁农场等单方块设施 | [modrinth.com/mod/easy-villagers](https://modrinth.com/mod/easy-villagers) |
| FallingTree | 辅助 | 支持整棵树一次性伐倒 | [modrinth.com/mod/fallingtree](https://modrinth.com/mod/fallingtree) |
| RightClickHarvest | 辅助 | 右键收割成熟作物并自动重新种植 | [modrinth.com/mod/rightclickharvest](https://modrinth.com/mod/rightclickharvest) |
| Net Music | 内容 | 游戏内 CD 播放器，可直接播放网易云流媒体音乐 | [modrinth.com/mod/net-music](https://modrinth.com/mod/net-music) |
| Net Music: Better Login | 附属 | Net Music 附属，支持扫码登录网易云账号（`/nmbl login`） | [modrinth.com/mod/net-music-better-login](https://modrinth.com/mod/net-music-better-login) |

---

### 世界生成

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Terralith | 内容 | 大幅重塑主世界地形与生物群系 | [modrinth.com/mod/terralith](https://modrinth.com/mod/terralith) |
| Tectonic | 内容 | 增强地形起伏，生成更宏伟的山脉与地貌 | [modrinth.com/mod/tectonic](https://modrinth.com/mod/tectonic) |
| Lithostitched | 依赖 | 世界生成模组的通用 API，供 Terralith 等使用 | [modrinth.com/mod/lithostitched](https://modrinth.com/mod/lithostitched) |

---

### 实用工具

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Just Enough Items (JEI) | 辅助 | 游戏内物品与合成配方查询 | [modrinth.com/mod/jei](https://modrinth.com/mod/jei) |
| Jade 🔍 | 辅助 | 准星悬停显示方块与实体信息 | [modrinth.com/mod/jade](https://modrinth.com/mod/jade) |
| Xaero's Minimap | 辅助 | 小地图，显示地形、实体与航点 | [modrinth.com/mod/xaeros-minimap](https://modrinth.com/mod/xaeros-minimap) |
| Xaero's World Map | 辅助 | 全地图，可查看已探索区域 | [modrinth.com/mod/xaeros-world-map](https://modrinth.com/mod/xaeros-world-map) |
| XaeroPlus | 附属 | Xaero 地图扩展，添加额外叠加层与功能 | [modrinth.com/mod/xaeroplus](https://modrinth.com/mod/xaeroplus) |
| WorldEdit | 辅助 | 强力的游戏内地图编辑工具 | [modrinth.com/mod/worldedit](https://modrinth.com/mod/worldedit) |
| Forgematica | 辅助 | 原版风格蓝图工具，支持结构预览与放置 | [modrinth.com/mod/forgematica](https://modrinth.com/mod/forgematica) |
| Inventory Profiles Next | 辅助 | 背包自动整理、物品锁定与快速补货 | [modrinth.com/mod/inventory-profiles-next](https://modrinth.com/mod/inventory-profiles-next) |
| AppleSkin | 辅助 | 显示饱食度与饥饿值的详细信息 | [modrinth.com/mod/appleskin](https://modrinth.com/mod/appleskin) |
| Shulker Box Tooltip | 辅助 | 悬停预览潜影盒内容 | [modrinth.com/mod/shulkerboxtooltip](https://modrinth.com/mod/shulkerboxtooltip) |
| Open Parties and Claims | 辅助 | 领地圈地与队伍管理系统 | [modrinth.com/mod/open-parties-and-claims](https://modrinth.com/mod/open-parties-and-claims) |
| Simple Voice Chat | 辅助 | 游戏内近距离语音通话 | [modrinth.com/mod/simple-voice-chat](https://modrinth.com/mod/simple-voice-chat) |
| Chunky | 辅助 | 预生成区块，减少探索时的卡顿 | [modrinth.com/mod/chunky](https://modrinth.com/mod/chunky) |
| NBT Autocomplete | 辅助 | 命令行 NBT 标签自动补全 | [modrinth.com/mod/nbt-autocomplete](https://modrinth.com/mod/nbt-autocomplete) |

---

### 客户端体验与性能优化

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Iris Shaders | 客户端 | 加载兼容 OptiFine 格式的光影包 | [modrinth.com/mod/iris](https://modrinth.com/mod/iris) |
| Sodium | 优化 | 替换原版渲染引擎，提升帧率并减少微卡顿 | [modrinth.com/mod/sodium](https://modrinth.com/mod/sodium) |
| RyoamicLights | 客户端 | 添加动态光源，使手持与掉落的发光物品照亮环境 | [modrinth.com/mod/ryoamiclights](https://modrinth.com/mod/ryoamiclights) |
| Yes Steve Model | 内容 | 替换原版玩家模型，提供自定义模型与动画支持 | [modrinth.com/mod/yes-steve-model](https://modrinth.com/mod/yes-steve-model) |
| Not Enough Animations | 客户端 | 将第一人称已有但第三人称缺失的动作补充到玩家模型 | [modrinth.com/mod/not-enough-animations](https://modrinth.com/mod/not-enough-animations) |
| [EMF] Entity Model Features | 客户端 | 支持资源包使用 OptiFine 格式的自定义实体模型 | [modrinth.com/mod/entity-model-features](https://modrinth.com/mod/entity-model-features) |
| [ETF] Entity Texture Features | 客户端 | 支持资源包使用发光、随机与自定义实体贴图 | [modrinth.com/mod/entitytexturefeatures](https://modrinth.com/mod/entitytexturefeatures) |
| Rock'n Roller | 客户端 | Item Scroller 的非官方 Forge 移植，提供物品栏滚轮搬运等操作 | [modrinth.com/mod/rocknroller](https://modrinth.com/mod/rocknroller) |
| ImmediatelyFast | 优化 | 优化即时模式、界面与实体渲染 | [modrinth.com/mod/immediatelyfast](https://modrinth.com/mod/immediatelyfast) |
| Entity Culling | 优化 | 跳过不可见方块实体与实体的渲染 | [modrinth.com/mod/entityculling](https://modrinth.com/mod/entityculling) |
| Cull Leaves | 优化 | 剔除树叶内部不可见面，降低渲染开销 | [modrinth.com/mod/cull-leaves](https://modrinth.com/mod/cull-leaves) |
| ModernFix | 优化 | 同时优化客户端与服务端的性能、内存占用并修复问题 | [modrinth.com/mod/modernfix](https://modrinth.com/mod/modernfix) |
| FerriteCore | 优化 | 同时降低客户端与服务端的内存占用 | [modrinth.com/mod/ferrite-core](https://modrinth.com/mod/ferrite-core) |

---

### 服务端管理

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| LuckPerms | 服务端 | 权限管理系统，支持精细化玩家权限配置 | [modrinth.com/mod/luckperms](https://modrinth.com/mod/luckperms) |
| CoreProtectNeo | 服务端 | 方块操作日志与回滚，防止破坏 | [modrinth.com/mod/coreprotectneo](https://modrinth.com/mod/coreprotectneo) |
| Curtain | 服务端 | 类似 Fabric Carpet 的技术工具，提供规则、假人与性能监控功能 | [modrinth.com/mod/curtain](https://modrinth.com/mod/curtain) |
| FTB Essentials | 服务端 | 提供传送、Home、Warp 等常用服务端指令 | [curseforge.com/minecraft/mc-mods/ftb-essentials-forge](https://www.curseforge.com/minecraft/mc-mods/ftb-essentials-forge) |
| TabTPS | 服务端 | 在 Tab 列表中显示服务器 TPS 与 MSPT | [modrinth.com/mod/tabtps](https://modrinth.com/mod/tabtps) |
| spark | 服务端 | 性能分析器，用于诊断服务端卡顿 | [modrinth.com/mod/spark](https://modrinth.com/mod/spark) |
| NetherPortalFix | 服务端 | 修复多人游戏中下界传送门目标错乱问题 | [modrinth.com/mod/netherportalfix](https://modrinth.com/mod/netherportalfix) |

---

### 依赖库

| 模组 | 类型 | 说明 | 链接 |
| :-- | :-- | :-- | :-- |
| Geckolib | 依赖 | 3D 动画库，供多个内容模组使用 | [modrinth.com/mod/geckolib](https://modrinth.com/mod/geckolib) |
| Architectury API | 依赖 | 跨平台模组开发 API | [modrinth.com/mod/architectury-api](https://modrinth.com/mod/architectury-api) |
| KubeJS | 依赖 | 脚本化模组配置与合成修改框架 | [modrinth.com/mod/kubejs](https://modrinth.com/mod/kubejs) |
| Rhino | 依赖 | KubeJS 的 JavaScript 运行时 | [modrinth.com/mod/rhino](https://modrinth.com/mod/rhino) |
| Kotlin for Forge | 依赖 | Kotlin 语言运行时，供使用 Kotlin 的模组使用 | [modrinth.com/mod/kotlin-for-forge](https://modrinth.com/mod/kotlin-for-forge) |
| CreativeCore | 依赖 | 通用工具库，供多个模组使用 | [modrinth.com/mod/creativecore](https://modrinth.com/mod/creativecore) |
| Moonlight Lib | 依赖 | 通用工具库，供 Supplementaries 等模组使用 | [modrinth.com/mod/moonlight](https://modrinth.com/mod/moonlight) |
| Puzzles Lib | 依赖 | 通用工具库，供多个模组使用 | [modrinth.com/mod/puzzles-lib](https://modrinth.com/mod/puzzles-lib) |
| Patchouli | 依赖 | 游戏内指南书框架 | [modrinth.com/mod/patchouli](https://modrinth.com/mod/patchouli) |
| Curios API | 依赖 | 扩展装备槽位 API | [modrinth.com/mod/curios](https://modrinth.com/mod/curios) |
| Cloth Config API | 依赖 | 模组配置界面 API | [modrinth.com/mod/cloth-config](https://modrinth.com/mod/cloth-config) |
| Balm | 依赖 | 跨平台模组工具库，供 NetherPortalFix 等使用 | [modrinth.com/mod/balm](https://modrinth.com/mod/balm) |
| Sophisticated Core | 依赖 | Sophisticated Backpacks 的核心库 | [modrinth.com/mod/sophisticated-core](https://modrinth.com/mod/sophisticated-core) |
| Melody | 依赖 | 基于 OpenAL 的背景音乐播放库 | [modrinth.com/mod/melody](https://modrinth.com/mod/melody) |
| DragonLib | 依赖 | 基于 Architectury API 的跨加载器模组库与开发框架 | [modrinth.com/mod/dragonlib](https://modrinth.com/mod/dragonlib) |

## 构建与发布

使用 Python 3.11+ 标准库和 Packwiz。发布还需要 Git。下列命令从仓库根目录运行，也可以从其他目录通过脚本绝对路径调用。

```sh
python3 tools/pack.py --help
python3 tools/pack.py version
python3 tools/pack.py build
python3 tools/pack.py build -o /tmp/Cinderworks.mrpack
```

默认输出到 `build/Cinderworks-<version>.mrpack`。自定义相对路径以调用目录为准。构建会刷新索引，若发现过期则保留刷新结果并停止，请检查差异后重试。只有构建验证通过才会替换已有输出。

### 构建内容

- `pack.toml` 顶层 `version` 使用无 `v` 前缀的 SemVer。标题模板 `client-overrides/config/customwindowtitle-client.toml` 的 `title` 中须有一个 `@PACK_VERSION@`，构建时替换为版本号，保留游戏使用的 `{mcversion}`。
- Packwiz 导出后，工具将 `client-overrides/` 和可选的 `server-overrides/` 写到归档顶层。直接运行 Packwiz 导出会缺少这些文件。
- 构建需联网。工具从 GitHub 最新正式 Release 下载汉化资源包，检查 SHA-256 和 ZIP 完整性后嵌入 `client-overrides/resourcepacks/`。新增资源包时在 `tools/build.py` 的 `RESOURCE_PACKS` 添加仓库名和文件名正则。避免与本地资源包同名。

### 发布版本

在 `CHANGELOG.md` 顶部的 `## [Unreleased]` 下填写玩家可见的变更。保留原有版本章节和底部对比链接。空章节或只有分类标题时不能发布。先提交无关改动并处理未跟踪文件，发布只允许修改 `pack.toml`、`index.toml` 和 `CHANGELOG.md`。

```sh
# 指定目标版本，在本地创建提交和标签
python3 tools/pack.py release 1.4.0-beta.1

# 也可一步发布并推送当前分支和标签至 origin
python3 tools/pack.py release 1.4.0-beta.1 --push

# 已在 pack.toml 填好版本时可省略版本参数
python3 tools/pack.py release --push
```

发布工具先检查工作区和标签，更新版本，按本地日期归档日志并重建空的 Unreleased 章节，然后刷新索引、执行临时构建、提交并创建 `v<version>` 标签。默认只在本地操作 Git。构建或推送失败时保留已完成的改动，修复问题后可用同一版本重试，已归档的日期不会改变。

### GitHub Actions

推送匹配版本的标签会触发 `python3 tools/pack.py ci`。标签可带或不带 `v`，必须与整合包版本一致。GitHub Release 正文取自该版本的日志章节，唯一附件为 `Cinderworks.mrpack`。预发布版本自动标记为 Pre-release。手动触发只生成带短提交号的开发构建，不创建 Release。

运行离线测试使用 `python3 -m unittest discover -s tools/tests`。测试在临时仓库中验证发布，不向真实远端推送。

## 致谢

感谢 Create、各个附属模组及本整合包所使用的全部开源项目作者

## 许可证

本整合包采用 [MIT 许可证](LICENSE) 授权。

**重要说明：**

- 本许可证仅适用于整合包的配置文件、脚本和自定义内容
- 整合包中的各个模组 **各自拥有独立的许可证**
- 使用或分发本整合包时，请确保遵守各模组的许可证要求
- 部分模组可能禁止商业使用或有其他使用限制
