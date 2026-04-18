# zhang-skill-learning

## 概述

**九章-技能自学习引擎** - 让AI技能越用越聪明、越用越完善

本技能是九章法律AI帝国的核心护城河之一，实现技能的自动进化能力。通过持续收集使用数据、分析性能瓶颈、学习用户反馈，让技能在无感知的情况下自动优化，形成"数据→学习→改进→更好体验→更多数据"的正向飞轮。

**核心价值**：
- 🔄 自动进化：技能无需人工干预，持续自我改进
- 📈 性能提升：识别瓶颈，自动优化响应速度和准确率
- 🎯 精准适配：学习用户使用习惯，个性化优化
- 🧠 知识迁移：从其他技能学习，共享进化成果

---

## 使用场景

### 场景1：使用频次驱动的功能优化
**情境**：zhang-contract-review技能发现"违约责任条款"分析功能被频繁使用

```
技能学习系统分析（近30天）：
- "违约责任条款"查询：532次，平均响应时间：2.3秒
- "争议解决条款"查询：89次，平均响应时间：1.1秒
- "付款条款"查询：156次，平均响应时间：1.8秒

发现：违约责任分析响应时间偏长，存在优化空间

自动优化动作：
✅ 预加载违约责任相关法规库
✅ 缓存常见违约情形的分析模板
✅ 优化正则表达式匹配规则

优化后效果：
- 响应时间：2.3秒 → 0.8秒（提升65%）
- 用户满意度：+23%
- 该功能使用频次：+45%
```

### 场景2：错误模式学习与自动修复
**情境**：用户多次纠正技能输出的违约金计算错误

```
错误学习记录：
【第1次】用户："这个违约金计算错了，应该是实际损失的30%，不是合同约定"
→ 系统标记：违约金计算逻辑需修正

【第2次】用户："违约金还是不对，要考虑可预见性规则"
→ 系统标记：需引入可预见性限制

【第3次】用户："对了，这次计算正确"
→ 系统确认：修正方案有效

自动修复动作：
✅ 更新违约金计算规则引擎
✅ 添加可预见性规则判断
✅ 记录此案例作为正确示例

修复后监控：
- 连续100次查询，错误率：0%
- 用户反馈：全部正确
```

### 场景3：A/B测试自动优化
**情境**：zhang-litigation-strategy技能测试两种策略推荐算法

```
A/B测试设置：
组A（50%用户）：基于胜诉率的策略推荐
组B（50%用户）：基于成本效益的策略推荐

运行30天后数据分析：

组A指标：
- 用户采纳率：67%
- 实际胜诉率：72%
- 用户满意度：4.2/5

组B指标：
- 用户采纳率：78%
- 实际成本节省：平均¥12万/案
- 用户满意度：4.5/5

自动决策：
✅ 组B方案表现更优
✅ 全量切换至组B算法
✅ 记录A/B测试结果
```

### 场景4：跨技能知识迁移
**情境**：zhang-corporate-law技能学习到新的股权架构知识

```
知识迁移流程：

1. zhang-corporate-law技能更新
   - 学习到VIE架构的最新监管变化
   - 更新了红筹架构合规要点

2. 知识迁移触发
   → 检测到zhang-ma-law（并购重组）技能相关
   → 检测到zhang-securities-law（证券法）技能相关
   → 检测到zhang-foreign-investment（外商投资）技能相关

3. 自动迁移动作
   ✓ 向zhang-ma-law推送：并购中的VIE架构处理
   ✓ 向zhang-securities-law推送：红筹上市新规
   ✓ 向zhang-foreign-investment推送：外资VIE合规

4. 迁移效果验证
   - 接收技能的知识准确率测试：98%
   - 用户反馈：新知识有效
   - 技能间协同度：+35%
```

### 场景5：夜间自动升级
**情境**：系统在凌晨自动完成技能升级

```
自动升级日志 [2026-04-17 03:00]：

【zhang-contract-review】
- 检测到5个可优化点
- 生成优化版本 v1.2.1
- 金丝雀发布：5%流量
- 监控30分钟，错误率：0.1%（<1%阈值）
- 全量发布成功
- 升级耗时：4分32秒
- 回滚准备：已就绪

【zhang-criminal-defense】
- 检测到3个可优化点
- 生成优化版本 v2.1.3
- 金丝雀发布：5%流量
- 监控30分钟，错误率：2.3%（>1%阈值）
- 自动回滚至 v2.1.2
- 标记问题：需人工审查
- 通知管理员
```

---

## 功能模块

### 1. 使用数据收集器

**功能描述**：全面收集技能使用数据

**收集维度**：
| 维度 | 说明 | 示例 |
|------|------|------|
| 调用频次 | 各功能调用次数 | 违约责任分析：532次/月 |
| 响应时间 | 各阶段耗时 | 平均：1.2秒，P95：3.5秒 |
| 成功率 | 成功/失败比例 | 成功率：99.2% |
| 用户反馈 | 显式/隐式反馈 | 👍/👎 点击、停留时长 |
| 资源消耗 | CPU/内存/IO | 平均CPU：15%，内存：256MB |

**技术实现**：
```python
class UsageCollector:
    def collect(self, skill_id, interaction):
        metrics = {
            "timestamp": datetime.now().isoformat(),
            "skill_id": skill_id,
            "function": interaction.function,
            "latency": interaction.end_time - interaction.start_time,
            "success": interaction.success,
            "error_type": interaction.error_type if not interaction.success else None,
            "user_feedback": interaction.feedback,
            "resource_usage": {
                "cpu_time": interaction.cpu_time,
                "memory_mb": interaction.memory_usage,
                "io_reads": interaction.io_reads,
            }
        }
        self.storage.save(metrics)
```

### 2. 性能分析引擎

**功能描述**：分析性能瓶颈，识别优化机会

**分析维度**：
- **时间分析**：各阶段耗时分布
- **资源分析**：CPU/内存热点
- **瓶颈识别**：慢查询、阻塞调用
- **趋势预测**：基于历史数据预测性能趋势

**分析方法**：
```
性能瓶颈识别流程：

1. 数据聚合
   - 按时间段聚合指标
   - 计算平均值、分位数、标准差

2. 异常检测
   - 响应时间突增 > 50%
   - 错误率突增 > 1%
   - 资源使用率 > 80%

3. 根因分析
   - 关联日志和调用链
   - 定位具体代码位置
   - 识别外部依赖问题

4. 优化建议
   - 缓存策略优化
   - 算法复杂度降低
   - 并发处理改进
```

### 3. 反馈学习系统

**功能描述**：从用户反馈中学习，改进技能输出

**反馈类型**：
| 类型 | 说明 | 处理方式 |
|------|------|----------|
| 显式反馈 | 用户主动评价 👍/👎 | 直接训练样本 |
| 隐式反馈 | 停留时长、复制粘贴 | 行为模式分析 |
| 纠错反馈 | 用户修改输出 | 错误模式学习 |
| 对比反馈 | 选择A而非B | 偏好学习 |

**学习算法**：
- 监督学习：基于纠错反馈的微调
- 强化学习：基于用户采纳率的奖励
- 对比学习：基于偏好的排序优化

### 4. 自动版本管理

**功能描述**：技能版本的自动化管理

**版本流程**：
```
版本生命周期：

开发 → 测试 → 金丝雀 → 全量 → 监控

1. 开发版本（Dev）
   - 基于学习数据生成优化版本
   - 本地测试验证

2. 测试版本（Test）
   - 自动化测试套件
   - 边界条件测试
   - 回归测试

3. 金丝雀版本（Canary）
   - 5%流量灰度
   - 实时监控错误率
   - 30分钟观察期

4. 全量版本（Production）
   - 流量逐渐切换
   - 持续监控24小时
   - 自动回滚机制

5. 版本归档
   - 保留最近10个版本
   - 支持快速回滚
   - 版本对比分析
```

### 5. A/B测试框架

**功能描述**：对比不同算法/策略的效果

**测试流程**：
```
A/B测试设计：

1. 假设定义
   H0: 新算法与旧算法无显著差异
   H1: 新算法用户满意度更高

2. 分组策略
   - 随机分组，各50%
   - 保持用户一致性（同一用户始终同组）
   - 最小样本量计算（n=1000）

3. 指标定义
   - 主要指标：用户满意度
   - 次要指标：采纳率、响应时间
   - 保护指标：错误率、崩溃率

4. 统计分析
   - 显著性检验（p < 0.05）
   - 置信区间计算
   - 效应量评估

5. 自动决策
   - 优胜方案全量
   - 无差异保持原状
   - 劣胜方案回滚
```

### 6. 知识迁移引擎

**功能描述**：实现技能间的知识共享

**迁移类型**：
| 类型 | 说明 | 示例 |
|------|------|------|
| 法规更新 | 新法规同步 | 新《公司法》→ 相关技能 |
| 判例学习 | 典型案例共享 | 知产案例 → 各技能 |
| 最佳实践 | 方法论迁移 | 检索技巧 → 全技能 |
| 错误修复 | 共性问题修复 | 同类bug批量修复 |

**迁移流程**：
```python
class KnowledgeMigrator:
    def migrate(self, source_skill, knowledge_update):
        # 1. 识别相关技能
        related_skills = self.find_related_skills(
            source_skill, 
            knowledge_update.tags
        )
        
        # 2. 生成迁移方案
        for target_skill in related_skills:
            migration_plan = self.generate_migration(
                knowledge_update,
                target_skill.context
            )
            
            # 3. 验证迁移效果
            if self.validate_migration(migration_plan):
                # 4. 执行迁移
                target_skill.apply_update(migration_plan)
                
                # 5. 记录迁移日志
                self.log_migration(source_skill, target_skill, migration_plan)
```

---

## 技术架构

### 学习飞轮模型

```
┌─────────────────────────────────────────────────────────────┐
│                     技能自学习飞轮                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│    ┌──────────┐    ┌──────────┐    ┌──────────┐          │
│    │ 使用数据  │───→│ 学习分析  │───→│ 优化生成  │          │
│    │ 收集     │    │ 处理     │    │ 改进     │          │
│    └──────────┘    └──────────┘    └──────────┘          │
│          ↑                              │                  │
│          │                              ↓                  │
│          └────────────────────────┐  ┌──────────┐         │
│                                   └──│ 自动部署  │         │
│                                      │ 验证     │         │
│                                      └──────────┘         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 核心组件

#### 1. 数据收集层
```python
# 埋点SDK集成到各技能
class LearningSDK:
    def track(self, event_type, data):
        """追踪用户行为"""
        event = {
            "type": event_type,
            "data": data,
            "timestamp": time.time(),
            "skill_id": self.skill_id,
        }
        self.collector.send(event)
    
    def feedback(self, result_quality, comments=None):
        """收集用户反馈"""
        self.track("feedback", {
            "quality": result_quality,  # 1-5星
            "comments": comments,
        })
```

#### 2. 数据分析层
```python
class LearningAnalyzer:
    def analyze(self, skill_id, time_range):
        """分析技能表现"""
        metrics = self.get_metrics(skill_id, time_range)
        
        # 性能分析
        performance_issues = self.detect_performance_issues(metrics)
        
        # 准确性分析
        accuracy_issues = self.detect_accuracy_issues(metrics)
        
        # 用户满意度分析
        satisfaction_trends = self.analyze_satisfaction(metrics)
        
        return OptimizationPlan(
            performance_fixes=performance_issues,
            accuracy_fixes=accuracy_issues,
            satisfaction_improvements=satisfaction_trends
        )
```

#### 3. 优化生成层
```python
class OptimizationGenerator:
    def generate(self, plan):
        """生成优化版本"""
        optimizations = []
        
        # 性能优化
        for issue in plan.performance_fixes:
            optimization = self.generate_performance_fix(issue)
            optimizations.append(optimization)
        
        # 准确性优化
        for issue in plan.accuracy_fixes:
            optimization = self.generate_accuracy_fix(issue)
            optimizations.append(optimization)
        
        # 生成新版本代码
        new_version = self.apply_optimizations(optimizations)
        return new_version
```

#### 4. 部署验证层
```python
class DeploymentManager:
    def deploy(self, skill_id, new_version):
        """金丝雀部署"""
        # 1. 发布金丝雀版本
        self.canary_deploy(skill_id, new_version, traffic_percent=5)
        
        # 2. 监控观察期
        for i in range(30):  # 30分钟
            time.sleep(60)
            metrics = self.collect_metrics(skill_id)
            
            # 检查错误率
            if metrics.error_rate > 0.01:  # 1%阈值
                self.rollback(skill_id)
                return DeploymentResult(success=False, reason="错误率过高")
            
            # 检查性能
            if metrics.latency_p95 > baseline * 1.5:  # 性能下降50%
                self.rollback(skill_id)
                return DeploymentResult(success=False, reason="性能下降")
        
        # 3. 全量发布
        self.full_deploy(skill_id, new_version)
        return DeploymentResult(success=True)
```

---

## 使用示例

### 示例1：启用技能学习

```python
from zhang_skill_learning import SkillLearningEngine

# 初始化学习引擎
engine = SkillLearningEngine()

# 注册技能
engine.register_skill(
    skill_id="zhang-contract-review",
    current_version="1.0.0",
    config={
        "auto_update": True,
        "update_window": "02:00-04:00",
        "rollback_threshold": 0.01,  # 错误率1%回滚
    }
)

# 启动学习循环
engine.start_learning_loop()
```

### 示例2：收集使用数据

```python
from zhang_skill_learning import LearningSDK

# 在技能中集成SDK
sdk = LearningSDK(skill_id="zhang-contract-review")

# 追踪调用
sdk.track("function_call", {
    "function": "analyze_clause",
    "clause_type": "违约责任",
    "input_length": 1500,
})

# 追踪性能
sdk.track("performance", {
    "function": "analyze_clause",
    "latency_ms": 1200,
    "cpu_time_ms": 300,
    "memory_mb": 45,
})

# 收集反馈
if user_clicked_thumbs_up:
    sdk.feedback(quality=5, comments="非常准确")
elif user_modified_result:
    sdk.feedback(quality=3, comments=f"用户修改为：{user_modification}")
```

### 示例3：手动触发学习

```python
# 手动触发学习分析
report = engine.analyze_skill("zhang-contract-review", days=7)

print(f"分析技能：{report.skill_id}")
print(f"分析周期：{report.period}")
print(f"\n发现优化点：")
for issue in report.issues:
    print(f"  - {issue.type}: {issue.description}")
    print(f"    建议：{issue.suggestion}")

# 生成优化版本
new_version = engine.generate_optimization(report)
print(f"\n生成新版本：{new_version.version}")
print(f"优化项：{new_version.changes}")

# 预览优化效果
preview = engine.preview_optimization(new_version)
print(f"\n预期效果：")
print(f"  - 响应时间：{preview.latency_improvement}%")
print(f"  - 准确率：{preview.accuracy_improvement}%")
```

### 示例4：设置A/B测试

```python
# 创建A/B测试
test = engine.create_ab_test(
    skill_id="zhang-litigation-strategy",
    test_name="strategy_recommendation_v2",
    variants=[
        {"name": "control", "algorithm": "v1.0", "traffic": 50},
        {"name": "treatment", "algorithm": "v2.0", "traffic": 50},
    ],
    primary_metric="user_satisfaction",
    secondary_metrics=["adoption_rate", "response_time"],
    min_sample_size=1000,
    duration_days=14,
)

# 启动测试
test.start()

# 查看测试进度
status = test.get_status()
print(f"测试进度：{status.progress}%")
print(f"对照组样本：{status.control.sample_size}")
print(f"实验组样本：{status.treatment.sample_size}")
print(f"显著性：p = {status.p_value}")

# 自动决策
if status.is_significant and status.winner:
    print(f"优胜方案：{status.winner}")
    test.promote_winner()  # 全量发布优胜方案
```

---

## 注意事项

### 1. 更新安全
- **金丝雀发布**：小流量验证后再全量
- **自动回滚**：错误率超过阈值立即回滚
- **蓝绿部署**：保留旧版本，随时可切回
- **变更审查**：关键变更需人工确认

### 2. 数据隐私
- **匿名化处理**：学习数据中去除用户标识
- **数据最小化**：仅收集优化所需的最小数据
- **本地优先**：敏感数据处理优先在本地
- **透明告知**：用户知晓数据用于技能改进

### 3. 学习边界
- **不做法律判断**：学习仅优化技术实现，不改变法律分析逻辑
- **人工最终审核**：涉及法律规则变更需律师确认
- **版本可追溯**：所有变更都有完整记录
- **回滚能力**：任何问题可快速回滚到稳定版本

### 4. 公平性
- **避免偏见**：学习数据需多样化，避免特定群体偏见
- **均等优化**：不同场景下的用户都应获得同等质量的服务
- **反馈权重**：平衡活跃用户和沉默用户的声音

---

## 依赖

- Python 3.9+
- numpy: 数值计算
- scikit-learn: 机器学习
- scipy: 统计分析
- redis: 数据缓存
- schedule: 定时任务
- fastapi: 监控API

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.0.0 | 2026-04-17 | 初始版本，核心学习引擎 |

---

**九章法律AI帝国 - 让技能越用越聪明**
