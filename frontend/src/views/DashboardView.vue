<template>
  <div class="dashboard">
    <!-- 顶部 Hero 卡片 -->
    <div class="hero-section">
      <div class="hero-glow"></div>
      <div class="hero-card">
        <div class="hero-left">
          <div class="hero-badge">
            <span class="badge-dot"></span>
            系统运行正常
          </div>
          <h1 class="hero-title">
            投资组合
            <span class="hero-highlight">仪表盘</span>
          </h1>
          <p class="hero-sub">数据驱动决策 · 宪法驱动执行 · {{ currentDateStr }}</p>

          <!-- 关键指标 -->
          <div class="hero-metrics">
            <div class="metric-block primary">
              <div class="metric-label">总资产</div>
              <div class="metric-value num">{{ formatCurrency(portfolioStatus.totalAssets || 354850) }}</div>
              <div class="metric-trend up">
                <el-icon><CaretTop /></el-icon>
                <span>+{{ (totalReturnPct).toFixed(2) }}%</span>
              </div>
            </div>

            <div class="metric-divider"></div>

            <div class="metric-block">
              <div class="metric-label">现金余额</div>
              <div class="metric-value num">{{ formatCurrency(portfolioStatus.cashBalance || 82450) }}</div>
              <div class="metric-sub">现金比率 {{ cashRatio.toFixed(1) }}%</div>
            </div>

            <div class="metric-divider"></div>

            <div class="metric-block">
              <div class="metric-label">最大偏离度</div>
              <div class="metric-value num" :class="maxDeviation > 3 ? 'warning' : ''">
                {{ maxDeviation.toFixed(1) }}%
              </div>
              <div class="metric-sub" :class="hasThresholdBreach ? 'warning' : ''">
                {{ hasThresholdBreach ? '建议再平衡' : '配置良好' }}
              </div>
            </div>

            <div class="metric-divider"></div>

            <div class="metric-block">
              <div class="metric-label">下次再平衡</div>
              <div class="metric-value num">{{ daysToRebalance }} 天</div>
              <div class="metric-sub">{{ isRebalanceDay ? '📅 今日执行' : '⏱️ 持续监控' }}</div>
            </div>
          </div>
        </div>

        <div class="hero-right">
          <div class="asset-visual">
            <div class="asset-ring">
              <svg viewBox="0 0 200 200">
                <defs>
                  <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#6366f1" />
                    <stop offset="100%" stop-color="#8b5cf6" />
                  </linearGradient>
                  <linearGradient id="grad2" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#10b981" />
                    <stop offset="100%" stop-color="#34d399" />
                  </linearGradient>
                  <linearGradient id="grad3" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#f59e0b" />
                    <stop offset="100%" stop-color="#fb923c" />
                  </linearGradient>
                  <linearGradient id="grad4" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#ec4899" />
                    <stop offset="100%" stop-color="#f472b6" />
                  </linearGradient>
                </defs>
                <!-- 背景圆环 -->
                <circle cx="100" cy="100" r="75" fill="none" stroke="rgba(99, 102, 241, 0.08)" stroke-width="18" />
                <!-- 主圆环 -->
                <circle
                  v-for="(seg, i) in ringSegments"
                  :key="i"
                  cx="100"
                  cy="100"
                  r="75"
                  fill="none"
                  :stroke="seg.color"
                  stroke-width="18"
                  stroke-linecap="round"
                  :stroke-dasharray="seg.dashArray"
                  :stroke-dashoffset="seg.offset"
                  :style="{ transform: 'rotate(-90deg)', transformOrigin: '100px 100px' }"
                />
              </svg>
              <div class="ring-center">
                <div class="ring-label">资产配置</div>
                <div class="ring-value">{{ holdingsCount }} 类</div>
              </div>
            </div>

            <div class="asset-legend">
              <div v-for="(h, i) in holdings" :key="i" class="legend-item">
                <div class="legend-dot" :style="{ background: h.color }"></div>
                <div class="legend-info">
                  <span class="legend-name">{{ h.name }}</span>
                  <span class="legend-value">{{ h.percent?.toFixed(1) || 0 }}%</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 第二行：操作提醒 + 系统状态 -->
    <div class="second-row">
      <!-- 再平衡状态 -->
      <div class="info-card rebalance-card" :class="{ active: hasThresholdBreach }">
        <div class="card-header">
          <div class="card-icon-box purple">
            <el-icon><Refresh /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>再平衡状态</h3>
            <span class="card-sub">{{ rebalanceStatusText }}</span>
          </div>
        </div>

        <div class="asset-bars">
          <div v-for="(h, i) in holdings" :key="i" class="bar-row">
            <div class="bar-label">
              <span class="bar-name">{{ h.name }}</span>
              <span class="bar-percent num" :class="getStatusClass(h.deviation)">
                {{ h.deviation?.toFixed(2) || 0 }}%
              </span>
            </div>
            <div class="bar-track">
              <div
                class="bar-fill"
                :class="getStatusClass(h.deviation)"
                :style="{ width: Math.min(Math.abs(h.deviation || 0) * 10 + 5, 100) + '%' }"
              ></div>
            </div>
          </div>
        </div>

        <el-button
          class="action-btn"
          :type="hasThresholdBreach ? 'primary' : 'default'"
          @click="navigateTo('rebalance')"
        >
          <el-icon><ArrowRight /></el-icon>
          {{ hasThresholdBreach ? '立即执行再平衡' : '查看再平衡策略' }}
        </el-button>
      </div>

      <!-- 风险管理 -->
      <div class="info-card risk-card">
        <div class="card-header">
          <div class="card-icon-box orange">
            <el-icon><Warning /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>风险监控</h3>
            <span class="card-sub">组合回撤实时分析</span>
          </div>
        </div>

        <div class="risk-meters">
          <div class="risk-meter">
            <div class="meter-header">
              <span>组合整体回撤</span>
              <span class="num meter-value" :class="riskLevel">{{ portfolioStatus.drawdown?.toFixed(2) || 12.5 }}%</span>
            </div>
            <div class="meter-track">
              <div class="meter-segments">
                <div class="seg green"></div>
                <div class="seg yellow"></div>
                <div class="seg red"></div>
              </div>
              <div class="meter-pointer" :style="{ left: Math.min((portfolioStatus.drawdown || 12.5) * 3, 100) + '%' }"></div>
            </div>
            <div class="meter-labels">
              <span>安全</span>
              <span>警戒</span>
              <span>警报</span>
            </div>
          </div>

          <div class="risk-status-row">
            <div class="status-chip" :class="riskLevel">
              <el-icon><Monitor /></el-icon>
              <span>{{ riskLevelLabel }}</span>
            </div>
            <div class="status-chip info">
              <el-icon><Timer /></el-icon>
              <span>定投上浮 {{ smartInvestPct }}%</span>
            </div>
          </div>
        </div>

        <el-button class="action-btn" plain @click="navigateTo('risk')">
          <el-icon><ArrowRight /></el-icon>
          查看安全阀状态
        </el-button>
      </div>

      <!-- 信号中心 -->
      <div class="info-card signal-card">
        <div class="card-header">
          <div class="card-icon-box cyan">
            <el-icon><Bell /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>信号中心</h3>
            <span class="card-sub">系统自动生成执行信号</span>
          </div>
        </div>

        <div class="signal-levels">
          <div class="signal-level" v-for="(sig, i) in signalLevels" :key="i" :class="sig.level">
            <div class="signal-circle">
              <span>{{ 5 - i }}</span>
            </div>
            <div class="signal-info">
              <div class="signal-name">{{ sig.name }}</div>
              <div class="signal-desc">{{ sig.desc }}</div>
            </div>
            <el-tag :type="sig.tagType" size="small" effect="light">{{ sig.status }}</el-tag>
          </div>
        </div>

        <el-button class="action-btn" plain type="warning" @click="navigateTo('signal')">
          <el-icon><ArrowRight /></el-icon>
          查看所有信号
        </el-button>
      </div>
    </div>

    <!-- 第三行：网格策略 + 资产传承 + 交易历史 -->
    <div class="third-row">
      <div class="info-card grid-card">
        <div class="card-header">
          <div class="card-icon-box pink">
            <el-icon><Grid /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>网格策略</h3>
            <span class="card-sub">附属战术策略</span>
          </div>
        </div>

        <div class="grid-status">
          <div class="grid-champion">
            <span class="champion-label">负偏离冠军</span>
            <span class="champion-value">{{ gridChampion }}</span>
          </div>

          <div class="grid-divider"></div>

          <div class="grid-stats">
            <div class="grid-stat">
              <div class="stat-label">网格数量</div>
              <div class="stat-value num">{{ gridStrategy?.gridCount || 3 }}</div>
            </div>
            <div class="grid-stat">
              <div class="stat-label">破网次数</div>
              <div class="stat-value num">{{ gridStrategy?.brokenCount || 0 }}</div>
            </div>
            <div class="grid-stat">
              <div class="stat-label">累计收益</div>
              <div class="stat-value num success">+¥{{ ((gridStrategy?.profit || 0) / 10000).toFixed(2) }}万</div>
            </div>
          </div>
        </div>

        <el-button class="action-btn" plain type="success" @click="navigateTo('grid')">
          <el-icon><ArrowRight /></el-icon>
          查看网格详情
        </el-button>
      </div>

      <div class="info-card heritage-card">
        <div class="card-header">
          <div class="card-icon-box green">
            <el-icon><Present /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>资产传承</h3>
            <span class="card-sub">长期主义 · 世代传承</span>
          </div>
        </div>

        <div class="heritage-vision">
          <div class="vision-quote">
            <el-icon class="quote-icon"><Reading /></el-icon>
            <p>"财富的本质不在于积累，而在于时间上的配置。"</p>
          </div>

          <div class="heritage-tags">
            <el-tag effect="plain" size="medium" type="primary">遗嘱安排</el-tag>
            <el-tag effect="plain" size="medium" type="success">指定交易授权</el-tag>
            <el-tag effect="plain" size="medium" type="warning">持久授权书</el-tag>
          </div>

          <div class="heritage-status">
            <el-progress
              :percentage="85"
              :stroke-width="6"
              :show-text="false"
              color="#10b981"
            />
            <span class="heritage-text num">传承架构完成 85%</span>
          </div>
        </div>

        <el-button class="action-btn" plain @click="navigateTo('inheritance')">
          <el-icon><ArrowRight /></el-icon>
          查看传承计划
        </el-button>
      </div>

      <div class="info-card history-card">
        <div class="card-header">
          <div class="card-icon-box blue">
            <el-icon><Document /></el-icon>
          </div>
          <div class="card-title-area">
            <h3>最近交易</h3>
            <span class="card-sub">操作日志 · 宪法执行记录</span>
          </div>
        </div>

        <div class="history-list">
          <div v-for="(tx, i) in recentTrades" :key="i" class="history-item">
            <div class="history-icon" :class="tx.type">
              <el-icon>
                <component :is="tx.type === 'buy' ? 'Plus' : 'Minus'" />
              </el-icon>
            </div>
            <div class="history-info">
              <div class="history-title">{{ tx.asset }}</div>
              <div class="history-time">{{ tx.date }}</div>
            </div>
            <div class="history-amount" :class="tx.type">
              <span class="num">{{ tx.type === 'buy' ? '+' : '-' }}{{ tx.amount }}</span>
              <span class="history-sub">{{ tx.reason }}</span>
            </div>
          </div>
        </div>

        <el-button class="action-btn" plain @click="navigateTo('history')">
          <el-icon><ArrowRight /></el-icon>
          查看完整历史
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { usePortfolioStore } from '../stores/portfolio'
import {
  Refresh, Warning, Bell, Monitor, Timer, Grid, Present, Reading, Document,
  ArrowRight, CaretTop, Plus, Minus
} from '@element-plus/icons-vue'

const router = useRouter()
const portfolioStore = usePortfolioStore()

// 模拟数据 + store 数据混合
const portfolioStatus = computed(() => portfolioStore.portfolioStatus || {
  totalAssets: 354850.92,
  cashBalance: 82450.15,
  drawdown: 12.5,
  nextRebalanceDate: new Date(Date.now() + 30 * 86400000).toISOString()
})

const holdings = computed(() => {
  const base = portfolioStore.holdings || [
    { name: '沪深300', percent: 20, deviation: 2.1, marketValue: 70970, color: '#6366f1' },
    { name: '创业板', percent: 20, deviation: -0.8, marketValue: 70970, color: '#10b981' },
    { name: '中证500', percent: 15, deviation: 1.2, marketValue: 53228, color: '#f59e0b' },
    { name: '纳指100', percent: 20, deviation: 4.2, marketValue: 70970, color: '#ec4899' },
    { name: '标普500', percent: 15, deviation: 0.6, marketValue: 53228, color: '#06b6d4' },
    { name: '国债/现金', percent: 10, deviation: -7.3, marketValue: 35485, color: '#8b5cf6' }
  ]
  return base
})

const gridStrategy = computed(() => portfolioStore.gridStrategy || {
  gridCount: 3, brokenCount: 0, profit: 12800, status: 'active'
})

const holdingsCount = computed(() => holdings.value.length)
const maxDeviation = computed(() => Math.max(...holdings.value.map(h => Math.abs(h.deviation || 0))))
const hasThresholdBreach = computed(() => maxDeviation.value > 3)

const currentDateStr = computed(() => {
  const d = new Date()
  return `${d.getFullYear()}年${d.getMonth() + 1}月${d.getDate()}日`
})

const daysToRebalance = computed(() => {
  const next = new Date(portfolioStatus.value.nextRebalanceDate)
  const now = new Date()
  return Math.max(0, Math.ceil((next.getTime() - now.getTime()) / 86400000))
})
const isRebalanceDay = computed(() => daysToRebalance.value === 0)

const cashRatio = computed(() => {
  return (portfolioStatus.value.cashBalance / portfolioStatus.value.totalAssets) * 100
})

const totalReturnPct = computed(() => 12.45)
const smartInvestPct = ref(50)

const riskLevel = computed(() => {
  const d = portfolioStatus.value.drawdown || 12.5
  if (d > 25) return 'danger'
  if (d > 15) return 'warning'
  return 'safe'
})

const riskLevelLabel = computed(() => {
  if (riskLevel.value === 'danger') return '橙色预警'
  if (riskLevel.value === 'warning') return '黄色警戒'
  return '运行正常'
})

const rebalanceStatusText = computed(() =>
  hasThresholdBreach.value ? '检测到权重偏离阈值' : '配置在容忍区间内'
)

const gridChampion = computed(() => {
  const negatives = holdings.value.filter(h => (h.deviation || 0) < 0)
  if (negatives.length === 0) return '暂无'
  return negatives.reduce((a, b) => (a.deviation || 0) < (b.deviation || 0) ? a : b).name
})

const signalLevels = computed(() => [
  { name: '阈值再平衡', desc: '最大偏离 ' + maxDeviation.value.toFixed(1) + '%', level: 'l3', tagType: hasThresholdBreach.value ? 'warning' : 'success', status: hasThresholdBreach.value ? '触发' : '正常' },
  { name: '定时再平衡', desc: daysToRebalance.value + ' 天后执行', level: 'l4', tagType: 'info', status: '等待' },
  { name: '回撤预警', desc: '当前回撤 ' + (portfolioStatus.value.drawdown || 12.5).toFixed(1) + '%', level: 'l5', tagType: riskLevel.value === 'safe' ? 'success' : 'warning', status: riskLevelLabel.value },
  { name: '安全阀', desc: '三重大腿阀监控中', level: 'l2', tagType: 'success', status: '待命' },
  { name: '本金动用', desc: '严格锁定 · 无计划', level: 'l1', tagType: 'info', status: '禁用' }
])

const recentTrades = ref([
  { asset: '沪深300ETF', amount: '¥12,500', date: '2025-06-10 · 季度定投', reason: '宪法执行', type: 'buy' },
  { asset: '创业板ETF', amount: '¥12,500', date: '2025-06-10 · 季度定投', reason: '宪法执行', type: 'buy' },
  { asset: '纳指100', amount: '¥8,320', date: '2025-05-28 · 阈值再平衡', reason: '超额配置', type: 'sell' },
  { asset: '国债ETF', amount: '¥6,800', date: '2025-05-28 · 阈值再平衡', reason: '补足配置', type: 'buy' }
])

const ringSegments = computed(() => {
  const circumference = 2 * Math.PI * 75
  const total = holdings.value.reduce((s, h) => s + (h.percent || 0), 0) || 100
  let offset = 0
  return holdings.value.map((h, i) => {
    const len = ((h.percent || 0) / total) * circumference
    const seg = {
      dashArray: `${len} ${circumference - len}`,
      offset: -offset,
      color: ['#6366f1', '#10b981', '#f59e0b', '#ec4899', '#06b6d4', '#8b5cf6'][i % 6]
    }
    offset += len
    return seg
  })
})

const formatCurrency = (v: number) => `¥${(v / 10000).toFixed(2)}万`

const getStatusClass = (d: number | undefined) => {
  const abs = Math.abs(d || 0)
  if (abs > 5) return 'danger'
  if (abs > 2) return 'warning'
  return 'safe'
}

const navigateTo = (name: string) => router.push({ name })

onMounted(() => {
  portfolioStore.fetchHoldings()
  portfolioStore.fetchGridStrategy()
  portfolioStore.fetchPortfolioStatus()
})
</script>

<style scoped lang="scss">
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 24px;
  min-width: 0;
}

/* ========== Hero 区 ========== */
.hero-section {
  position: relative;
}

.hero-glow {
  position: absolute;
  top: -30px;
  left: -30px;
  right: -30px;
  bottom: -30px;
  background:
    radial-gradient(ellipse 400px 200px at 10% 0%, rgba(99, 102, 241, 0.2), transparent),
    radial-gradient(ellipse 400px 200px at 90% 100%, rgba(139, 92, 246, 0.15), transparent),
    radial-gradient(ellipse 300px 150px at 50% 50%, rgba(236, 72, 153, 0.08), transparent);
  z-index: 0;
  pointer-events: none;
  filter: blur(30px);
}

.hero-card {
  position: relative;
  z-index: 1;
  background:
    linear-gradient(135deg, rgba(99, 102, 241, 0.95) 0%, rgba(139, 92, 246, 0.92) 50%, rgba(236, 72, 153, 0.9) 100%);
  border-radius: 24px;
  padding: 36px 40px;
  display: flex;
  gap: 40px;
  box-shadow: 0 20px 60px rgba(99, 102, 241, 0.3);
  overflow: hidden;

  &::before {
    content: '';
    position: absolute;
    top: 0;
    right: 0;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 70%);
    pointer-events: none;
  }
}

.hero-left {
  flex: 1;
  position: relative;
  z-index: 1;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.18);
  backdrop-filter: blur(8px);
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.2);
  margin-bottom: 16px;
}

.badge-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #10b981;
  box-shadow: 0 0 8px #10b981;
  animation: pulse 2s infinite;
}

.hero-title {
  font-size: 34px;
  font-weight: 800;
  color: white;
  margin: 0 0 8px;
  letter-spacing: -0.03em;
  line-height: 1.2;
}

.hero-highlight {
  background: linear-gradient(90deg, #fff, rgba(255,255,255,0.7));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-sub {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.75);
  margin: 0 0 28px;
  letter-spacing: 0.02em;
}

.hero-metrics {
  display: flex;
  align-items: stretch;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.metric-block {
  flex: 1;
  padding: 0 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;

  &.primary {
    .metric-value {
      font-size: 28px;
      font-weight: 800;
    }
  }
}

.metric-label {
  font-size: 11px;
  color: rgba(255, 255, 255, 0.7);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  font-weight: 500;
}

.metric-value {
  font-size: 22px;
  font-weight: 700;
  color: white;
  letter-spacing: -0.02em;

  &.warning {
    color: #fbbf24;
    text-shadow: 0 0 20px rgba(251, 191, 36, 0.5);
  }
}

.metric-trend {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: #86efac;
  font-weight: 600;
  margin-top: 2px;

  .el-icon { font-size: 14px; }
}

.metric-sub {
  font-size: 11px;
  color: rgba(255, 255, 255, 0.65);
  margin-top: 2px;

  &.warning { color: #fbbf24; }
}

.metric-divider {
  width: 1px;
  background: linear-gradient(to bottom, transparent, rgba(255,255,255,0.2), transparent);
  margin: 0 4px;
}

.hero-right {
  width: 280px;
  flex-shrink: 0;
  position: relative;
  z-index: 1;
}

.asset-visual {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-radius: 20px;
  padding: 24px;
  height: 100%;
  display: flex;
  flex-direction: column;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.asset-ring {
  position: relative;
  width: 100%;
  aspect-ratio: 1;
  margin-bottom: 20px;

  svg {
    width: 100%;
    height: 100%;
    filter: drop-shadow(0 4px 20px rgba(0,0,0,0.15));
  }
}

.ring-center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}

.ring-label {
  font-size: 11px;
  color: rgba(255, 255, 255, 0.75);
  margin-bottom: 4px;
  letter-spacing: 0.05em;
}

.ring-value {
  font-size: 22px;
  font-weight: 800;
  color: white;
  letter-spacing: -0.02em;
}

.asset-legend {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.legend-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}

.legend-info {
  flex: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
}

.legend-name {
  color: rgba(255, 255, 255, 0.85);
  font-weight: 500;
}

.legend-value {
  color: white;
  font-weight: 700;
}

/* ========== 第二行 ========== */
.second-row,
.third-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.info-card {
  background: white;
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 4px 24px rgba(15, 23, 42, 0.06);
  border: 1px solid #f1f5f9;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;

  &:hover {
    box-shadow: 0 12px 40px rgba(15, 23, 42, 0.1);
    transform: translateY(-2px);
    border-color: #e2e8f0;
  }

  &.active {
    border-color: rgba(99, 102, 241, 0.3);
  }
}

.card-header {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  margin-bottom: 20px;
}

.card-icon-box {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;

  .el-icon {
    font-size: 20px;
    color: white;
  }

  &.purple {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    box-shadow: 0 6px 16px rgba(99, 102, 241, 0.3);
  }
  &.orange {
    background: linear-gradient(135deg, #f59e0b, #fb923c);
    box-shadow: 0 6px 16px rgba(245, 158, 11, 0.3);
  }
  &.cyan {
    background: linear-gradient(135deg, #06b6d4, #22d3ee);
    box-shadow: 0 6px 16px rgba(6, 182, 212, 0.3);
  }
  &.pink {
    background: linear-gradient(135deg, #ec4899, #f472b6);
    box-shadow: 0 6px 16px rgba(236, 72, 153, 0.3);
  }
  &.green {
    background: linear-gradient(135deg, #10b981, #34d399);
    box-shadow: 0 6px 16px rgba(16, 185, 129, 0.3);
  }
  &.blue {
    background: linear-gradient(135deg, #3b82f6, #60a5fa);
    box-shadow: 0 6px 16px rgba(59, 130, 246, 0.3);
  }
}

.card-title-area {
  flex: 1;
  min-width: 0;
}

.card-title-area h3 {
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 2px;
  letter-spacing: -0.02em;
}

.card-sub {
  font-size: 12px;
  color: #94a3b8;
}

/* 再平衡 - 条带 */
.asset-bars {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 18px;
  flex: 1;
}

.bar-row {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.bar-label {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  font-weight: 500;
}

.bar-name { color: #475569; }

.bar-percent {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.02em;

  &.safe { color: #10b981; }
  &.warning { color: #f59e0b; }
  &.danger { color: #ef4444; }
}

.bar-track {
  height: 6px;
  background: #f1f5f9;
  border-radius: 4px;
  overflow: hidden;
  position: relative;
}

.bar-fill {
  height: 100%;
  border-radius: 4px;
  transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);

  &.safe { background: linear-gradient(90deg, #10b981, #34d399); }
  &.warning { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
  &.danger { background: linear-gradient(90deg, #ef4444, #f87171); }
}

/* 风险 - 仪表盘 */
.risk-meters {
  margin-bottom: 18px;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.risk-meter {
  .meter-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 12px;
    color: #64748b;
    margin-bottom: 10px;
    font-weight: 500;
  }

  .meter-value {
    font-size: 20px;
    font-weight: 800;

    &.safe { color: #10b981; }
    &.warning { color: #f59e0b; }
    &.danger { color: #ef4444; }
  }

  .meter-track {
    position: relative;
    height: 10px;
    margin-bottom: 8px;
  }

  .meter-segments {
    display: flex;
    height: 100%;
    border-radius: 6px;
    overflow: hidden;

    .seg {
      flex: 1;
      transition: opacity 0.3s;
    }
    .green { background: linear-gradient(90deg, #10b981, #34d399); }
    .yellow { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
    .red { background: linear-gradient(90deg, #ef4444, #f87171); }
  }

  .meter-pointer {
    position: absolute;
    top: -3px;
    width: 16px;
    height: 16px;
    background: white;
    border: 3px solid #0f172a;
    border-radius: 50%;
    transform: translateX(-50%);
    box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    transition: left 0.5s cubic-bezier(0.4, 0, 0.2, 1);
  }

  .meter-labels {
    display: flex;
    justify-content: space-between;
    font-size: 10.5px;
    color: #94a3b8;
  }
}

.risk-status-row {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.status-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 10px;
  font-size: 12px;
  font-weight: 600;

  .el-icon { font-size: 13px; }

  &.safe { background: rgba(16, 185, 129, 0.12); color: #10b981; }
  &.warning { background: rgba(245, 158, 11, 0.12); color: #f59e0b; }
  &.danger { background: rgba(239, 68, 68, 0.12); color: #ef4444; }
  &.info { background: rgba(99, 102, 241, 0.12); color: #6366f1; }
}

/* 信号等级 */
.signal-levels {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 18px;
  flex: 1;
}

.signal-level {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  background: #f8fafc;
  border-radius: 12px;
  transition: all 0.2s ease;
  border: 1px solid transparent;

  &:hover {
    background: white;
    border-color: #e2e8f0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  }
}

.signal-circle {
  width: 28px;
  height: 28px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 800;
  flex-shrink: 0;

  .l1 & { background: linear-gradient(135deg, #fecaca, #fee2e2); color: #991b1b; }
  .l2 & { background: linear-gradient(135deg, #fed7aa, #ffedd5); color: #9a3412; }
  .l3 & { background: linear-gradient(135deg, #fde68a, #fef3c7); color: #854d0e; }
  .l4 & { background: linear-gradient(135deg, #bfdbfe, #dbeafe); color: #1e40af; }
  .l5 & { background: linear-gradient(135deg, #bbf7d0, #dcfce7); color: #166534; }
}

.signal-info {
  flex: 1;
  min-width: 0;
}

.signal-name {
  font-size: 13px;
  font-weight: 600;
  color: #0f172a;
  margin-bottom: 2px;
}

.signal-desc {
  font-size: 11px;
  color: #94a3b8;
}

/* 通用按钮 */
.action-btn {
  width: 100%;
  height: 44px;
  border-radius: 12px !important;
  font-weight: 600;
  font-size: 13.5px;
  margin-top: auto !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 6px;
}

/* ========== 第三行 ========== */
.grid-status {
  margin-bottom: 18px;
  background: linear-gradient(135deg, #fdf2f8, #fef7ff);
  border-radius: 14px;
  padding: 16px;
  border: 1px solid rgba(236, 72, 153, 0.15);
}

.grid-champion {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  padding-bottom: 14px;
  border-bottom: 1px dashed rgba(236, 72, 153, 0.2);
}

.champion-label {
  font-size: 11px;
  color: #be185d;
  font-weight: 500;
  letter-spacing: 0.05em;
}

.champion-value {
  font-size: 18px;
  font-weight: 800;
  color: #be185d;
}

.grid-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  padding-top: 14px;
}

.grid-stat {
  text-align: center;
}

.stat-label {
  font-size: 11px;
  color: #94a3b8;
  margin-bottom: 4px;
}

.stat-value {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;

  &.success { color: #10b981; }
}

/* 资产传承 */
.heritage-vision {
  margin-bottom: 18px;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.vision-quote {
  background: linear-gradient(135deg, #f0fdf4, #ecfdf5);
  padding: 14px 16px;
  border-radius: 12px;
  display: flex;
  align-items: flex-start;
  gap: 10px;
  border: 1px solid rgba(16, 185, 129, 0.15);
}

.quote-icon {
  font-size: 18px;
  color: #10b981;
  margin-top: 2px;
  flex-shrink: 0;
}

.vision-quote p {
  margin: 0;
  font-size: 12.5px;
  color: #166534;
  line-height: 1.6;
  font-style: italic;
}

.heritage-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.heritage-tags :deep(.el-tag) {
  border-radius: 8px;
}

.heritage-status {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  margin-top: auto;
}

.heritage-text {
  font-size: 12px;
  color: #475569;
  font-weight: 600;
}

/* 历史记录 */
.history-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 18px;
  flex: 1;
}

.history-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  background: #f8fafc;
  border-radius: 12px;
  transition: all 0.2s ease;

  &:hover {
    background: white;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  }
}

.history-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;

  .el-icon { font-size: 16px; color: white; }

  &.buy { background: linear-gradient(135deg, #10b981, #34d399); }
  &.sell { background: linear-gradient(135deg, #f59e0b, #fb923c); }
}

.history-info {
  flex: 1;
  min-width: 0;
}

.history-title {
  font-size: 13px;
  font-weight: 600;
  color: #0f172a;
}

.history-time {
  font-size: 11px;
  color: #94a3b8;
  margin-top: 2px;
}

.history-amount {
  text-align: right;

  &.buy { color: #10b981; }
  &.sell { color: #f59e0b; }

  .num {
    font-size: 14px;
    font-weight: 700;
  }

  .history-sub {
    font-size: 10.5px;
    color: #94a3b8;
    display: block;
    margin-top: 2px;
  }
}

/* ========== 动画 ========== */
@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.7; transform: scale(1.15); }
}

/* ========== 响应式 ========== */
@media (max-width: 1200px) {
  .hero-card { flex-direction: column; padding: 28px; }
  .hero-right { width: 100%; }
  .asset-visual { flex-direction: row; align-items: center; gap: 24px; }
  .asset-ring { width: 180px; margin-bottom: 0; }
}

@media (max-width: 900px) {
  .second-row,
  .third-row { grid-template-columns: 1fr; }
  .hero-metrics { flex-wrap: wrap; gap: 16px; }
  .metric-divider { display: none; }
  .metric-block { flex: 1; min-width: 120px; padding: 0; }
}

@media (max-width: 600px) {
  .hero-card { padding: 20px; }
  .hero-title { font-size: 24px; }
  .asset-visual { flex-direction: column; }
}
</style>
