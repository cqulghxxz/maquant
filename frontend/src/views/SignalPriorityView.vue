<template>
  <div class="signal-priority-container">
    <el-card header="信号等级与冲突处理法典" class="signal-card">
      <!-- 信号等级定义 -->
      <el-card header="信号等级定义" class="signal-levels">
        <el-table :data="signalLevels" style="width: 100%" stripe>
          <el-table-column prop="level" label="等级" width="80" align="center">
            <template #default="{ row }">
              <el-tag :type="getLevelTagType(row.level)" size="large">
                {{ row.level }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="name" label="信号名称" width="180" />
          <el-table-column prop="trigger" label="触发来源" />
          <el-table-column prop="priority" label="优先级" width="100" align="center">
            <template #default="{ row }">
              <el-rate 
                v-model="row.priorityValue" 
                :max="5" 
                disabled 
                show-score 
                text-color="#ff9900" 
                score-template="{value}"
              />
            </template>
          </el-table-column>
          <el-table-column prop="action" label="规定动作" />
        </el-table>
      </el-card>

      <!-- 当前活跃信号 -->
      <el-card header="当前活跃信号" class="active-signals" style="margin-top: 20px;">
        <el-alert
          v-if="hasActiveSignals"
          :title="`检测到 ${activeSignalsCount} 个活跃信号`"
          :type="getHighestSignalAlertType()"
          :description="`最高优先级信号：${highestPrioritySignal.name}（${highestPrioritySignal.level}）`"
          show-icon
          :closable="false"
        />
        
        <div v-if="hasActiveSignals" class="signal-conflict-resolution">
          <el-divider />
          <h4>📋 冲突裁决结果</h4>
          <el-card shadow="hover" style="margin-top: 15px;">
            <div class="resolution-result">
              <div class="final-signal">
                <h5>最终执行信号：</h5>
                <el-tag :type="getLevelTagType(finalSignal.level)" size="large">
                  {{ finalSignal.level }} - {{ finalSignal.name }}
                </el-tag>
                <p class="signal-description">{{ finalSignal.description }}</p>
              </div>
              
              <div class="conflict-rules" style="margin-top: 15px;">
                <h5>裁决依据：</h5>
                <ul>
                  <li v-for="rule in appliedRules" :key="rule">{{ rule }}</li>
                </ul>
              </div>
              
              <div class="execution-actions" style="margin-top: 20px; text-align: center;">
                <el-button type="primary" size="large" @click="executeFinalSignal">
                  <el-icon><Check /></el-icon>
                  执行最终信号
                </el-button>
                <el-button type="warning" size="large" @click="reviewConflictDetails">
                  <el-icon><View /></el-icon>
                  查看冲突详情
                </el-button>
              </div>
            </div>
          </el-card>
        </div>
        
        <el-result
          v-else
          icon="success"
          title="无活跃信号冲突"
          sub-title="系统运行正常，所有信号按优先级顺序执行"
        >
          <template #extra>
            <el-button type="primary" @click="refreshSignalStatus">刷新状态</el-button>
          </template>
        </el-result>
      </el-card>

      <!-- 冲突处理规则 -->
      <el-card header="冲突处理规则" class="conflict-rules" style="margin-top: 20px;">
        <el-collapse v-model="activeRules">
          <el-collapse-item title="1. 高等级优先原则" name="1">
            <div class="rule-content">
              <p><strong>规则说明：</strong>低等级信号必须无条件服从高等级信号。</p>
              <p><strong>应用场景：</strong>L1信号优先于所有其他信号，L2信号优先于L3/L4信号。</p>
              <el-alert
                title="示例：L1 vs 任何其他信号 → 执行L1"
                type="warning"
                :closable="false"
                style="margin-top: 10px;"
              />
            </div>
          </el-collapse-item>
          
          <el-collapse-item title="2. 风险优先原则" name="2">
            <div class="rule-content">
              <p><strong>规则说明：</strong>在同等级或近似等级冲突中，控制风险的信号优先于追求收益的信号。</p>
              <p><strong>应用场景：</strong>L2内部冲突时，止损阀优先于止盈阀。</p>
              <el-alert
                title="示例：L2内部冲突 → 基本面止损阀/流动性减仓阀 > 泡沫止盈阀"
                type="warning"
                :closable="false"
                style="margin-top: 10px;"
              />
            </div>
          </el-collapse-item>
          
          <el-collapse-item title="3. 数据刷新原则" name="3">
            <div class="rule-content">
              <p><strong>规则说明：</strong>当高等级信号执行后，系统必须基于最新的持仓数据重新计算所有低等级信号是否依然有效。</p>
              <p><strong>应用场景：</strong>L2操作执行完毕后，重新计算L3/L4信号。</p>
              <el-alert
                title="示例：L2执行后 → 重新计算权重 → 生成新的L3/L4信号"
                type="info"
                :closable="false"
                style="margin-top: 10px;"
              />
            </div>
          </el-collapse-item>
        </el-collapse>
      </el-card>

      <!-- 冲突场景模拟 -->
      <el-card header="冲突场景模拟" class="conflict-simulation" style="margin-top: 20px;">
        <el-form :model="simulation" label-width="120px">
          <el-form-item label="模拟场景">
            <el-select v-model="simulation.scenario" placeholder="选择冲突场景">
              <el-option label="L1 vs L2 - 紧急动用本金 vs 安全阀" value="l1_vs_l2" />
              <el-option label="L2 vs L3 - 安全阀 vs 阈值再平衡" value="l2_vs_l3" />
              <el-option label="L3 vs L4 - 阈值再平衡 vs 定时再平衡" value="l3_vs_l4" />
              <el-option label="L2内部冲突 - 止盈阀 vs 止损阀" value="l2_internal" />
            </el-select>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="runSimulation">运行模拟</el-button>
          </el-form-item>
        </el-form>
        
        <div v-if="simulation.result" class="simulation-result" style="margin-top: 15px;">
          <el-alert
            :title="simulation.result.title"
            :type="simulation.result.type"
            :description="simulation.result.description"
            show-icon
          />
        </div>
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// 信号等级定义
const signalLevels = ref([
  {
    level: 'L1',
    name: '紧急动用本金信号',
    trigger: '附录二 2.5节',
    priorityValue: 5,
    priority: '最高',
    action: '暂停一切其他投资操作'
  },
  {
    level: 'L2', 
    name: '极端情况安全阀信号',
    trigger: '第六章 6.2节',
    priorityValue: 4,
    priority: '极高', 
    action: '必须立即执行，防止不可逆损失'
  },
  {
    level: 'L3',
    name: '阈值再平衡信号',
    trigger: '第四章 4.1节',
    priorityValue: 3,
    priority: '高',
    action: '下一个交易日执行，维持组合结构'
  },
  {
    level: 'L4',
    name: '定时再平衡信号', 
    trigger: '第四章 4.2 & 4.3节',
    priorityValue: 2,
    priority: '常规',
    action: '按计划执行，系统性复位'
  },
  {
    level: 'L5',
    name: '回撤预警信号',
    trigger: '第六章 6.1节',
    priorityValue: 1,
    priority: '提示',
    action: '无需直接操作，需高度重视'
  }
])

// 当前活跃信号（模拟数据）
const activeSignals = ref([
  { level: 'L3', name: '阈值再平衡信号', description: '510330.XSHG权重突破容忍区间' },
  { level: 'L4', name: '季度定投信号', description: '4月1日季度定投执行' }
])

// 冲突裁决结果
const finalSignal = ref({
  level: 'L3',
  name: '阈值再平衡信号',
  description: '根据高等级优先原则，L3信号优先于L4信号执行'
})

const appliedRules = ref([
  '高等级优先原则：L3信号优先级高于L4信号',
  '风险优先原则：维持组合结构风险控制优先于常规维护'
])

// 冲突模拟
const simulation = ref({
  scenario: '',
  result: null as any
})

const activeRules = ref(['1', '2', '3'])

// 计算属性
const hasActiveSignals = computed(() => activeSignals.value.length > 0)
const activeSignalsCount = computed(() => activeSignals.value.length)
const highestPrioritySignal = computed(() => {
  return activeSignals.value.reduce((highest, current) => {
    const currentLevel = parseInt(current.level.replace('L', ''))
    const highestLevel = parseInt(highest.level.replace('L', ''))
    return currentLevel < highestLevel ? current : highest
  })
})

// 方法
const getLevelTagType = (level: string) => {
  const typeMap: Record<string, string> = {
    'L1': 'danger',
    'L2': 'danger', 
    'L3': 'warning',
    'L4': 'info',
    'L5': 'success'
  }
  return typeMap[level] || 'info'
}

const getHighestSignalAlertType = () => {
  const levelMap: Record<string, string> = {
    'L1': 'error',
    'L2': 'warning',
    'L3': 'info',
    'L4': 'success',
    'L5': 'success'
  }
  return levelMap[highestPrioritySignal.value.level] || 'info'
}

const executeFinalSignal = async () => {
  try {
    await ElMessageBox.confirm(
      `确认执行最终信号：${finalSignal.value.level} - ${finalSignal.value.name}？`,
      '确认执行',
      {
        confirmButtonText: '确认执行',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    ElMessage.success('信号执行中...')
    
  } catch (error) {
    ElMessage.info('执行已取消')
  }
}

const reviewConflictDetails = () => {
  ElMessageBox.alert(
    `冲突详情分析：\n\n` +
    `活跃信号：${activeSignals.value.map(s => `${s.level}-${s.name}`).join(', ')}\n` +
    `裁决结果：${finalSignal.value.level}优先执行\n` +
    `裁决依据：${appliedRules.value.join('; ')}`,
    '冲突详情'
  )
}

const refreshSignalStatus = () => {
  ElMessage.info('信号状态已刷新')
}

const runSimulation = () => {
  if (!simulation.value.scenario) {
    ElMessage.warning('请选择模拟场景')
    return
  }
  
  const scenarios: Record<string, any> = {
    'l1_vs_l2': {
      title: 'L1绝对优先',
      type: 'error',
      description: 'L1信号（紧急动用本金）优先于所有其他信号，包括L2安全阀信号'
    },
    'l2_vs_l3': {
      title: 'L2优先执行',
      type: 'warning', 
      description: 'L2安全阀信号执行后，重新计算L3阈值再平衡信号'
    },
    'l3_vs_l4': {
      title: 'L3优先执行',
      type: 'info',
      description: 'L3阈值再平衡优先于L4定时再平衡，执行后重新计算L4信号'
    },
    'l2_internal': {
      title: '风险优先原则',
      type: 'warning',
      description: 'L2内部冲突时，止损阀（基本面止损阀/流动性减仓阀）优先于止盈阀'
    }
  }
  
  simulation.value.result = scenarios[simulation.value.scenario]
}

onMounted(() => {
  console.log('信号等级与冲突处理页面已加载')
})
</script>

<style scoped>
.signal-priority-container {
  padding: 20px;
}

.signal-card {
  min-height: 600px;
}

.final-signal h5,
.conflict-rules h5 {
  margin: 0 0 10px 0;
  color: #333;
}

.signal-description {
  margin: 10px 0;
  color: #666;
}

.conflict-rules ul {
  margin: 10px 0;
  padding-left: 20px;
}

.conflict-rules li {
  margin: 5px 0;
  color: #666;
}

.rule-content {
  padding: 10px;
}

.rule-content p {
  margin: 8px 0;
  color: #333;
}

.execution-actions {
  text-align: center;
}

.simulation-result {
  margin-top: 15px;
}
</style>