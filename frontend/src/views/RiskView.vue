<template>
  <div class="risk-monitoring">
    <!-- 风控阀管理 -->
    <el-card header="风控阀管理" class="safety-valves-card" style="margin-bottom: 20px;">
      <el-tabs v-model="activeValveTab">
        <el-tab-pane label="泡沫止盈阀" name="bubble">
          <div class="valve-content">
            <el-descriptions title="触发条件" :column="2" border>
              <el-descriptions-item label="涨幅条件">从最近一个年度再平衡日起算，涨幅>80%</el-descriptions-item>
              <el-descriptions-item label="估值条件">PE-TTM分位数>历史90%</el-descriptions-item>
            </el-descriptions>
            <div style="margin-top: 20px;">
              <h4>规定动作：阶梯式止盈</h4>
              <p>将该ETF权重降至目标权重的75%。资金转入组合内权重最低的其他权益类ETF。</p>
            </div>
            <div style="margin-top: 20px;">
              <h4>返场机制</h4>
              <p>当PE-TTM分位数回落至<70%且收盘价重新站稳200日移动平均线时，启动补仓再平衡。</p>
            </div>
          </div>
        </el-tab-pane>
        
        <el-tab-pane label="基本面止损阀" name="fundamental">
          <div class="valve-content">
            <el-descriptions title="触发条件" :column="1" border>
              <el-descriptions-item label="永久性损毁迹象">
                - 标的资产面临无法交易的周期风险<br>
                - 指数编制规则发生重大负面变更<br>
                - ETF基金规模持续萎缩(连续60日低于5000万元)
              </el-descriptions-item>
            </el-descriptions>
            <div style="margin-top: 20px;">
              <h4>规定动作：无条件置换</h4>
              <p>清空该ETF持仓。资金按剩余目标权重分配至组合内其他资产。</p>
            </div>
          </div>
        </el-tab-pane>
        
        <el-tab-pane label="流动性减仓阀" name="liquidity">
          <div class="valve-content">
            <el-descriptions title="触发条件" :column="2" border>
              <el-descriptions-item label="回撤条件">组合整体回撤>40%</el-descriptions-item>
              <el-descriptions-item label="市场条件">超过3只权益类ETF成交量持续异常</el-descriptions-item>
            </el-descriptions>
            <div style="margin-top: 20px;">
              <h4>规定动作：战略性减仓</h4>
              <p>将整体权益仓位从90%降至70%。卖出顺序: 流动性好、跌幅小的标的优先。</p>
            </div>
            <div style="margin-top: 20px;">
              <h4>返场机制：阶梯式复位</h4>
              <p>一级返场：市场恐慌缓解，权益仓位提升至80%<br>二级返场：趋势初步确认，权益仓位复位至90%</p>
            </div>
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <!-- 风险概览卡片 -->
    <el-row :gutter="20" class="risk-overview">
      <el-col :span="6">
        <el-card class="risk-card">
          <div class="risk-content">
            <div class="risk-icon high-risk">
              <el-icon><Warning /></el-icon>
            </div>
            <div class="risk-info">
              <div class="risk-value">{{ highRiskCount }}</div>
              <div class="risk-label">高风险资产</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="risk-card">
          <div class="risk-content">
            <div class="risk-icon medium-risk">
              <el-icon><InfoFilled /></el-icon>
            </div>
            <div class="risk-info">
              <div class="risk-value">{{ mediumRiskCount }}</div>
              <div class="risk-label">中风险资产</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="risk-card">
          <div class="risk-content">
            <div class="risk-icon low-risk">
              <el-icon><SuccessFilled /></el-icon>
            </div>
            <div class="risk-info">
              <div class="risk-value">{{ lowRiskCount }}</div>
              <div class="risk-label">低风险资产</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="risk-card">
          <div class="risk-content">
            <div class="risk-icon total-risk">
              <el-icon><TrendCharts /></el-icon>
            </div>
            <div class="risk-info">
              <div class="risk-value">{{ totalRiskEvents }}</div>
              <div class="risk-label">风险事件总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 多层次风控法典 - 系统免疫系统 -->
    <el-card header="多层次风控法典" class="multi-level-risk-control">
      <!-- 组合整体回撤预警 -->
      <el-row :gutter="20" class="drawdown-warning">
        <el-col :span="8">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #faad14; font-weight: bold;">组合整体回撤监控</span>
            </template>
            <div class="drawdown-content">
              <div class="drawdown-value" :class="getDrawdownClass(portfolioDrawdown)">
                {{ (portfolioDrawdown * 100).toFixed(1) }}%
              </div>
              <div class="drawdown-label">权益类资产回撤幅度</div>
              <div class="drawdown-status" :class="getDrawdownStatusClass(portfolioDrawdown)">
                {{ getDrawdownStatus(portfolioDrawdown) }}
              </div>
            </div>
          </el-card>
        </el-col>
        
        <el-col :span="16">
          <el-card shadow="hover">
            <template #header>
              <span style="color: #faad14; font-weight: bold;">回撤预警规则</span>
            </template>
            <el-table :data="drawdownRules" size="small">
              <el-table-column prop="level" label="警戒级别" width="100">
                <template #default="{ row }">
                  <el-tag :type="row.tagType" size="small">{{ row.level }}</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="threshold" label="回撤幅度" width="100" />
              <el-table-column prop="action" label="规定动作" />
              <el-table-column label="当前状态" width="100">
                <template #default="{ row }">
                  <el-tag 
                    v-if="portfolioDrawdown > row.thresholdValue" 
                    type="danger" 
                    size="small"
                  >
                    已触发
                  </el-tag>
                  <el-tag v-else type="success" size="small">未触发</el-tag>
                </template>
              </el-table-column>
            </el-table>
          </el-card>
        </el-col>
      </el-row>

      <!-- 极端情况安全阀 -->
      <el-card header="极端情况安全阀" class="safety-valves" style="margin-top: 20px;">
        <el-row :gutter="20">
          <el-col :span="8">
            <el-card shadow="hover" class="valve-card">
              <template #header>
                <span style="color: #ff4d4f; font-weight: bold;">泡沫止盈阀</span>
              </template>
              <div class="valve-content">
                <p><strong>触发条件：</strong></p>
                <ul>
                  <li>涨幅 > 80%（自上次年度再平衡）</li>
                  <li>PE-TTM分位数 > 历史90%</li>
                </ul>
                <p><strong>规定动作：</strong></p>
                <p style="color: #ff4d4f;">阶梯式止盈：权重降至目标75%</p>
                <el-button 
                  v-if="bubbleValveTriggered" 
                  type="danger" 
                  size="small" 
                  @click="executeBubbleValve"
                >
                  执行止盈
                </el-button>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="valve-card">
              <template #header>
                <span style="color: #ff4d4f; font-weight: bold;">基本面止损阀</span>
              </template>
              <div class="valve-content">
                <p><strong>触发条件：</strong></p>
                <ul>
                  <li>地缘政治/退市风险</li>
                  <li>指数编制规则重大变更</li>
                  <li>基金规模持续萎缩</li>
                </ul>
                <p><strong>规定动作：</strong></p>
                <p style="color: #ff4d4f;">无条件置换：清空持仓</p>
                <el-button 
                  v-if="fundamentalValveTriggered" 
                  type="danger" 
                  size="small" 
                  @click="executeFundamentalValve"
                >
                  执行止损
                </el-button>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="valve-card">
              <template #header>
                <span style="color: #ff4d4f; font-weight: bold;">流动性减仓阀</span>
              </template>
              <div class="valve-content">
                <p><strong>触发条件：</strong></p>
                <ul>
                  <li>回撤 > 40%</li>
                  <li>半数ETF成交量持续低迷</li>
                </ul>
                <p><strong>规定动作：</strong></p>
                <p style="color: #ff4d4f;">战略性减仓：权益仓位90%→70%</p>
                <el-button 
                  v-if="liquidityValveTriggered" 
                  type="danger" 
                  size="small" 
                  @click="executeLiquidityValve"
                >
                  执行减仓
                </el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </el-card>

      <!-- 定投纪律与返场机制 -->
      <el-card header="定投纪律与返场机制" class="investment-discipline" style="margin-top: 20px;">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #1890ff; font-weight: bold;">智能定投规则</span>
              </template>
              <div class="discipline-content">
                <p><strong>基础定投：</strong>7,500元/季度</p>
                <p><strong>智能定投触发：</strong></p>
                <ul>
                  <li>159915/513100回撤 > 30%</li>
                  <li>连续三期定投上浮50%</li>
                </ul>
                <el-tag v-if="smartInvestmentTriggered" type="warning">智能定投已激活</el-tag>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #52c41a; font-weight: bold;">返场机制</span>
              </template>
              <div class="return-mechanism">
                <p><strong>泡沫止盈返场：</strong>PE回落+站稳200日均线</p>
                <p><strong>流动性减仓返场：</strong>阶梯式复位(70%→80%→90%)</p>
                <el-button 
                  v-if="canReturnToMarket" 
                  type="success" 
                  size="small" 
                  @click="executeReturnToMarket"
                >
                  执行返场
                </el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </el-card>
    </el-card>

    <!-- 极度风险控制 - 阈值再平衡 -->
    <el-card header="极度风险控制" class="extreme-risk-control">
      <el-alert
        v-if="hasThresholdBreach"
        title="⚠️ 紧急风险警报：检测到资产权重突破容忍区间"
        type="error"
        :description="`${thresholdBreachCount}个资产超出容忍区间，建议立即执行阈值再平衡`"
        show-icon
        :closable="false"
      />
      
      <div v-if="hasThresholdBreach" class="emergency-actions">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #ff4d4f; font-weight: bold;">阈值再平衡操作</span>
              </template>
              <p><strong>触发条件：</strong>资产权重突破容忍区间</p>
              <p><strong>执行目标：</strong>精确调整至目标权重</p>
              <p><strong>资金设置：</strong>当期投入资金 = 0元</p>
              <div style="margin-top: 15px;">
                <el-button type="danger" size="large" @click="executeThresholdRebalance">
                  <el-icon><Warning /></el-icon>
                  立即执行阈值再平衡
                </el-button>
              </div>
            </el-card>
          </el-col>
          <el-col :span="12">
            <el-card shadow="hover">
              <template #header>
                <span style="color: #faad14; font-weight: bold;">风险资产清单</span>
              </template>
              <el-table :data="thresholdBreachAssets" size="small">
                <el-table-column prop="etfName" label="风险资产" />
                <el-table-column label="当前权重">
                  <template #default="{ row }">
                    <span style="color: #ff4d4f;">{{ (row.currentWeight * 100).toFixed(1) }}%</span>
                  </template>
                </el-table-column>
                <el-table-column label="容忍区间">
                  <template #default="{ row }">
                    {{ (row.minWeight * 100).toFixed(1) }}% - {{ (row.maxWeight * 100).toFixed(1) }}%
                  </template>
                </el-table-column>
                <el-table-column label="偏离程度">
                  <template #default="{ row }">
                    <span style="color: #ff4d4f;">{{ (Math.abs(row.deviation) * 100).toFixed(1) }}%</span>
                  </template>
                </el-table-column>
              </el-table>
            </el-card>
          </el-col>
        </el-row>
      </div>
      
      <div v-else class="safe-status">
        <el-result
          icon="success"
          title="组合状态安全"
          sub-title="所有资产权重均在容忍区间内"
        >
          <template #extra>
            <el-button type="primary" @click="refreshRiskStatus">刷新状态</el-button>
          </template>
        </el-result>
      </div>
    </el-card>

    <!-- 权重偏离监控 -->
    <el-card header="权重偏离监控" class="deviation-monitor">
      <el-table :data="deviationData" style="width: 100%">
        <el-table-column prop="etfCode" label="ETF代码" width="120" />
        <el-table-column prop="etfName" label="资产名称" />
        <el-table-column label="当前权重" width="120">
          <template #default="{ row }">
            {{ (row.currentWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="目标权重" width="120">
          <template #default="{ row }">
            {{ (row.targetWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="偏离幅度" width="120">
          <template #default="{ row }">
            <span :class="getDeviationClass(row.deviation)">
              {{ (row.deviation * 100).toFixed(1) }}%
            </span>
          </template>
        </el-table-column>
        <el-table-column label="容忍区间" width="150">
          <template #default="{ row }">
            {{ (row.minWeight * 100).toFixed(1) }}% - {{ (row.maxWeight * 100).toFixed(1) }}%
          </template>
        </el-table-column>
        <el-table-column label="风险状态" width="120">
          <template #default="{ row }">
            <el-tag :type="getRiskType(row.deviation)" size="small">
              {{ getRiskStatus(row.deviation) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button 
              v-if="Math.abs(row.deviation) > 0.05" 
              type="primary" 
              size="small"
              @click="handleRebalance(row)"
            >
              立即再平衡
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 风险警报 -->
    <el-card header="风险警报" class="risk-alerts">
      <el-timeline>
        <el-timeline-item
          v-for="(alert, index) in riskAlerts"
          :key="index"
          :timestamp="alert.timestamp"
          :type="getAlertType(alert.level)"
          placement="top"
        >
          <el-card shadow="hover">
            <template #header>
              <div class="alert-header">
                <span class="alert-title">{{ alert.title }}</span>
                <el-tag :type="getAlertType(alert.level)" size="small">
                  {{ alert.level }}
                </el-tag>
              </div>
            </template>
            <p>{{ alert.description }}</p>
            <div class="alert-actions">
              <el-button type="primary" size="small" @click="handleAlertAction(alert)">
                查看详情
              </el-button>
              <el-button size="small" @click="markAsRead(alert)">
                标记已读
              </el-button>
            </div>
          </el-card>
        </el-timeline-item>
      </el-timeline>
    </el-card>

    <!-- 操作审计日志 -->
    <el-card header="操作审计日志" class="audit-log">
      <el-table :data="auditLogs" style="width: 100%">
        <el-table-column prop="timestamp" label="时间" width="180" />
        <el-table-column prop="operation" label="操作类型" width="120" />
        <el-table-column prop="user" label="操作人" width="100" />
        <el-table-column prop="details" label="操作详情" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === '成功' ? 'success' : 'danger'" size="small">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120">
          <template #default="{ row }">
            <el-button link @click="viewAuditDetails(row)">
              查看详情
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <div class="pagination-container">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :total="totalAuditLogs"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Warning, InfoFilled, SuccessFilled, TrendCharts } from '@element-plus/icons-vue'

// 风控阀管理相关数据
const activeValveTab = ref('bubble')

// 多层次风控法典相关数据
const portfolioDrawdown = ref(0.12) // 模拟12%回撤

// 回撤预警规则
const drawdownRules = ref([
  {
    level: '黄色预警',
    threshold: '>15%',
    thresholdValue: 0.15,
    action: '检查持仓，准备备用现金流，审视风控规则',
    tagType: 'warning'
  },
  {
    level: '橙色预警',
    threshold: '>25%',
    thresholdValue: 0.25,
    action: '严格执行阈值再平衡，定投金额上浮50%',
    tagType: 'warning'
  }
])

// 安全阀状态
const bubbleValveTriggered = ref(false)
const fundamentalValveTriggered = ref(false)
const liquidityValveTriggered = ref(false)

// 定投纪律状态
const smartInvestmentTriggered = ref(true)
const canReturnToMarket = ref(false)

// 回撤相关计算方法
const getDrawdownClass = (drawdown: number) => {
  if (drawdown > 0.25) return 'drawdown-critical'
  if (drawdown > 0.15) return 'drawdown-warning'
  return 'drawdown-normal'
}

const getDrawdownStatus = (drawdown: number) => {
  if (drawdown > 0.25) return '橙色预警'
  if (drawdown > 0.15) return '黄色预警'
  return '安全状态'
}

const getDrawdownStatusClass = (drawdown: number) => {
  if (drawdown > 0.25) return 'status-critical'
  if (drawdown > 0.15) return 'status-warning'
  return 'status-normal'
}

// 安全阀操作方法
const executeBubbleValve = () => {
  ElMessageBox.confirm('确定执行泡沫止盈阀操作吗？', '确认止盈', {
    type: 'warning'
  }).then(() => {
    ElMessage.success('泡沫止盈阀已执行：权重降至目标75%')
  })
}

const executeFundamentalValve = () => {
  ElMessageBox.confirm('确定执行基本面止损阀操作吗？', '确认止损', {
    type: 'warning'
  }).then(() => {
    ElMessage.success('基本面止损阀已执行：无条件置换持仓')
  })
}

const executeLiquidityValve = () => {
  ElMessageBox.confirm('确定执行流动性减仓阀操作吗？', '确认减仓', {
    type: 'warning'
  }).then(() => {
    ElMessage.success('流动性减仓阀已执行：权益仓位90%→70%')
  })
}

const executeReturnToMarket = () => {
  ElMessageBox.confirm('确定执行返场机制吗？', '确认返场', {
    type: 'success'
  }).then(() => {
    ElMessage.success('返场机制已执行：仓位逐步复位')
  })
}

// 极度风险控制相关数据
const hasThresholdBreach = computed(() => {
  return deviationData.value.some(item => 
    item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight
  )
})

const thresholdBreachCount = computed(() => {
  return deviationData.value.filter(item => 
    item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight
  ).length
})

const thresholdBreachAssets = computed(() => {
  return deviationData.value.filter(item => 
    item.currentWeight < item.minWeight || item.currentWeight > item.maxWeight
  )
})

// 极度风险控制方法
const executeThresholdRebalance = () => {
  ElMessageBox.confirm(
    '确定要执行阈值再平衡操作吗？\n\n' +
    '⚠️ 此操作将：\n' +
    '• 触发紧急风险控制机制\n' + 
    '• 将偏离资产精确调整至目标权重\n' +
    '• 当期投入资金设置为0元\n' +
    '• 生成详细操作清单',
    '确认阈值再平衡',
    {
      confirmButtonText: '立即执行',
      cancelButtonText: '取消',
      type: 'warning',
      dangerouslyUseHTMLString: true
    }
  ).then(() => {
    // 模拟阈值再平衡操作
    ElMessage.success('阈值再平衡操作已触发，正在生成操作清单...')
    
    // 这里可以调用后端API执行真正的阈值再平衡
    setTimeout(() => {
      ElMessage.success('阈值再平衡操作完成！偏离资产已调整至目标权重')
    }, 2000)
  }).catch(() => {
    ElMessage.info('已取消阈值再平衡操作')
  })
}

const refreshRiskStatus = () => {
  ElMessage.info('风险状态已刷新')
  // 这里可以调用API重新获取风险数据
}

// 权重偏离数据
const deviationData = ref([
  {
    etfCode: '510330.XSHG',
    etfName: '沪深300ETF',
    currentWeight: 0.28,
    targetWeight: 0.30,
    minWeight: 0.25,
    maxWeight: 0.35,
    deviation: -0.02
  },
  {
    etfCode: '159915.XSHE',
    etfName: '创业板ETF',
    currentWeight: 0.22,
    targetWeight: 0.20,
    minWeight: 0.14,
    maxWeight: 0.26,
    deviation: 0.02
  },
  {
    etfCode: '510500.XSHG',
    etfName: '中证500ETF',
    currentWeight: 0.13,
    targetWeight: 0.15,
    minWeight: 0.10,
    maxWeight: 0.20,
    deviation: -0.02
  },
  {
    etfCode: '513100.XSHG',
    etfName: '纳指ETF',
    currentWeight: 0.16,
    targetWeight: 0.15,
    minWeight: 0.09,
    maxWeight: 0.21,
    deviation: 0.01
  },
  {
    etfCode: '159920.XSHE',
    etfName: '恒生ETF',
    currentWeight: 0.11,
    targetWeight: 0.10,
    minWeight: 0.05,
    maxWeight: 0.15,
    deviation: 0.01
  },
  {
    etfCode: '511260.XSHG',
    etfName: '国债ETF',
    currentWeight: 0.10,
    targetWeight: 0.10,
    minWeight: 0.07,
    maxWeight: 0.13,
    deviation: 0.00
  }
])

// 风险警报数据
const riskAlerts = ref([
  {
    id: 1,
    title: '权重偏离预警',
    description: '沪深300ETF权重已接近容忍区间下限',
    level: '中等',
    timestamp: '2024-01-15 14:30:25',
    read: false
  },
  {
    id: 2,
    title: '再平衡操作完成',
    description: '季度定投再平衡操作已成功执行',
    level: '信息',
    timestamp: '2024-01-10 09:15:30',
    read: true
  },
  {
    id: 3,
    title: '网格策略破网',
    description: '创业板ETF网格策略已破网，持仓已合并回主组合',
    level: '警告',
    timestamp: '2024-01-05 16:45:12',
    read: false
  }
])

// 审计日志数据
const auditLogs = ref([
  {
    id: 1,
    timestamp: '2024-01-15 14:30:25',
    operation: '再平衡',
    user: '系统',
    details: '执行阈值再平衡操作，调整沪深300ETF持仓',
    status: '成功'
  },
  {
    id: 2,
    timestamp: '2024-01-10 09:15:30',
    operation: '定投',
    user: '系统',
    details: '执行季度定投再平衡，投入资金7500元',
    status: '成功'
  },
  {
    id: 3,
    timestamp: '2024-01-05 16:45:12',
    operation: '网格交易',
    user: '系统',
    details: '创业板ETF网格策略破网，持仓合并回主组合',
    status: '成功'
  },
  {
    id: 4,
    timestamp: '2024-01-01 10:00:00',
    operation: '配置修改',
    user: '管理员',
    details: '修改战略资产配置权重',
    status: '成功'
  }
])

// 分页参数
const currentPage = ref(1)
const pageSize = ref(10)
const totalAuditLogs = ref(40)

// 计算风险统计
const highRiskCount = computed(() => {
  return deviationData.value.filter(item => Math.abs(item.deviation) > 0.05).length
})

const mediumRiskCount = computed(() => {
  return deviationData.value.filter(item => 
    Math.abs(item.deviation) > 0.02 && Math.abs(item.deviation) <= 0.05
  ).length
})

const lowRiskCount = computed(() => {
  return deviationData.value.filter(item => Math.abs(item.deviation) <= 0.02).length
})

const totalRiskEvents = computed(() => {
  return riskAlerts.value.filter(alert => !alert.read).length
})

// 风险状态判断方法
const getDeviationClass = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return 'deviation-high'
  if (absDeviation > 0.02) return 'deviation-medium'
  return 'deviation-low'
}

const getRiskType = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return 'danger'
  if (absDeviation > 0.02) return 'warning'
  return 'success'
}

const getRiskStatus = (deviation: number) => {
  const absDeviation = Math.abs(deviation)
  if (absDeviation > 0.05) return '高风险'
  if (absDeviation > 0.02) return '中风险'
  return '低风险'
}

const getAlertType = (level: string) => {
  switch (level) {
    case '高危': return 'danger'
    case '警告': return 'warning'
    case '中等': return 'warning'
    case '信息': return 'info'
    default: return 'info'
  }
}

// 操作方法
const handleRebalance = (row: any) => {
  ElMessageBox.confirm(
    `确定要立即对 ${row.etfName} 执行再平衡操作吗？`,
    '确认再平衡',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    ElMessage.success(`已触发 ${row.etfName} 再平衡操作`)
  }).catch(() => {
    ElMessage.info('已取消再平衡操作')
  })
}

const handleAlertAction = (alert: any) => {
  ElMessage.info(`查看风险警报详情：${alert.title}`)
}

const markAsRead = (alert: any) => {
  alert.read = true
  ElMessage.success('警报已标记为已读')
}

const viewAuditDetails = (row: any) => {
  ElMessageBox.alert(row.details, '操作详情')
}

const handleSizeChange = (val: number) => {
  pageSize.value = val
  // 这里可以调用API获取新数据
}

const handleCurrentChange = (val: number) => {
  currentPage.value = val
  // 这里可以调用API获取新数据
}

onMounted(() => {
  // 初始化风险监控数据
  if (import.meta.env.MODE === 'development') {
    console.log('风险监控页面已加载')
  }
  
  // 这里可以调用API初始化数据
  initializeRiskData()
})

const initializeRiskData = () => {
  // 初始化风险数据的逻辑
  // 例如：调用API获取最新的风险状态
}
</script>

<style scoped lang="scss">
.risk-monitoring {
  padding: 20px;
  
  .multi-level-risk-control {
    margin-bottom: 20px;
    
    .drawdown-warning {
      margin-bottom: 20px;
      
      .drawdown-content {
        text-align: center;
        
        .drawdown-value {
          font-size: 32px;
          font-weight: bold;
          margin-bottom: 10px;
          
          &.drawdown-critical { color: #ff4d4f; }
          &.drawdown-warning { color: #faad14; }
          &.drawdown-normal { color: #52c41a; }
        }
        
        .drawdown-label {
          color: #8c8c8c;
          margin-bottom: 5px;
        }
        
        .drawdown-status {
          font-weight: bold;
          
          &.status-critical { color: #ff4d4f; }
          &.status-warning { color: #faad14; }
          &.status-normal { color: #52c41a; }
        }
      }
    }
    
    .safety-valves {
      .valve-card {
        .valve-content {
          ul {
            margin: 10px 0;
            padding-left: 20px;
            
            li {
              margin-bottom: 5px;
              font-size: 12px;
            }
          }
        }
      }
    }
    
    .investment-discipline {
      .discipline-content, .return-mechanism {
        p {
          margin: 5px 0;
        }
        
        ul {
          margin: 10px 0;
          padding-left: 20px;
          
          li {
            margin-bottom: 5px;
            font-size: 12px;
          }
        }
      }
    }
  }
  
  .risk-overview {
    margin-bottom: 20px;
    
    .risk-card {
      .risk-content {
        display: flex;
        align-items: center;
        
        .risk-icon {
          width: 60px;
          height: 60px;
          border-radius: 8px;
          display: flex;
          align-items: center;
          justify-content: center;
          margin-right: 15px;
          font-size: 24px;
          color: white;
          
          &.high-risk { background: #ff4d4f; }
          &.medium-risk { background: #faad14; }
          &.low-risk { background: #52c41a; }
          &.total-risk { background: #1890ff; }
        }
        
        .risk-info {
          .risk-value {
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 5px;
          }
          
          .risk-label {
            color: #8c8c8c;
            font-size: 14px;
          }
        }
      }
    }
  }
  
  .deviation-monitor {
    margin-bottom: 20px;
    
    .deviation-high {
      color: #ff4d4f;
      font-weight: bold;
    }
    
    .deviation-medium {
      color: #faad14;
      font-weight: bold;
    }
    
    .deviation-low {
      color: #52c41a;
    }
  }
  
  .risk-alerts {
    margin-bottom: 20px;
    
    .alert-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      
      .alert-title {
        font-weight: bold;
      }
    }
    
    .alert-actions {
      margin-top: 10px;
    }
  }
  
  .audit-log {
    .pagination-container {
      margin-top: 20px;
      text-align: right;
    }
  }
}
</style>