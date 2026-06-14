<template>
  <div class="dashboard">
    <!-- 资产概要 -->
    <div class="summary-row">
      <div class="summary-card main">
        <div class="label">总资产</div>
        <div class="value num">¥{{ formatAmount(portfolioStatus.totalAssets || 354850) }}</div>
        <div class="delta up num">+{{ totalReturnPct }}%</div>
      </div>

      <div class="summary-card">
        <div class="label">现金余额</div>
        <div class="value num">¥{{ formatAmount(portfolioStatus.cashBalance || 82450) }}</div>
        <div class="sub num">占比 {{ cashRatio }}%</div>
      </div>

      <div class="summary-card">
        <div class="label">下次再平衡</div>
        <div class="value num">{{ daysToRebalance }} 天</div>
        <div class="sub">{{ isRebalanceDay ? '今日执行' : '持续监控' }}</div>
      </div>

      <div class="summary-card">
        <div class="label">组合回撤</div>
        <div class="value num" :class="riskClass">{{ portfolioStatus.drawdown || 12.5 }}%</div>
        <div class="sub">{{ riskLabel }}</div>
      </div>
    </div>

    <!-- 配置与偏离 -->
    <div class="split-row">
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">战略资产配置</div>
          <div class="panel-sub">目标权重 · 当前偏离</div>
        </div>
        <div class="panel-body">
          <div v-for="(h, i) in holdings" :key="i" class="holding-row">
            <div class="holding-name">{{ h.name }}</div>
            <div class="holding-bar">
              <div class="target-mark" :style="{ left: (h.target || h.percent || 20) + '%' }"></div>
              <div
                class="actual-bar"
                :class="getStatus(Math.abs(h.deviation || 0))"
                :style="{ width: Math.min(Math.abs(h.percent || 20), 100) + '%' }"
              ></div>
            </div>
            <div class="holding-target num">{{ (h.target || h.percent || 20).toFixed(0) }}%</div>
            <div class="holding-deviation num" :class="getStatus(Math.abs(h.deviation || 0))">
              {{ h.deviation ? (h.deviation > 0 ? '+' : '') + h.deviation.toFixed(1) : '0' }}%
            </div>
          </div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">信号等级</div>
          <div class="panel-sub">基于宪法的自动决策</div>
        </div>
        <div class="panel-body">
          <div v-for="(s, i) in signals" :key="i" class="signal-row">
            <div class="signal-level">{{ 5 - i }}</div>
            <div class="signal-info">
              <div class="signal-name">{{ s.name }}</div>
              <div class="signal-desc">{{ s.desc }}</div>
            </div>
            <div class="signal-tag" :class="s.status">{{ s.statusText }}</div>
          </div>
        </div>
      </div>
    </div>

    <!-- 第三行 -->
    <div class="split-row">
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">网格策略</div>
          <div class="panel-sub">附属战术策略 · 冠军选择</div>
        </div>
        <div class="panel-body compact">
          <div class="grid-metrics">
            <div class="grid-metric">
              <div class="metric-label">负偏离冠军</div>
              <div class="metric-value">{{ gridChampion }}</div>
            </div>
            <div class="grid-metric">
              <div class="metric-label">网格数量</div>
              <div class="metric-value num">{{ gridStrategy?.gridCount || 3 }}</div>
            </div>
            <div class="grid-metric">
              <div class="metric-label">破网次数</div>
              <div class="metric-value num">{{ gridStrategy?.brokenCount || 0 }}</div>
            </div>
            <div class="grid-metric">
              <div class="metric-label">累计收益</div>
              <div class="metric-value num positive">+¥{{ ((gridStrategy?.profit || 1280) / 10000).toFixed(2) }}万</div>
            </div>
          </div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">最近交易</div>
          <div class="panel-sub">操作日志</div>
        </div>
        <div class="panel-body compact">
          <div class="trade-list">
            <div v-for="(t, i) in trades" :key="i" class="trade-row">
              <div class="trade-icon" :class="t.type">
                {{ t.type === 'buy' ? '+' : '−' }}
              </div>
              <div class="trade-body">
                <div class="trade-asset">{{ t.asset }}</div>
                <div class="trade-meta">{{ t.date }} · {{ t.reason }}</div>
              </div>
              <div class="trade-amount num">{{ t.type === 'buy' ? '+' : '-' }}{{ t.amount }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { usePortfolioStore } from '../stores/portfolio'

const portfolioStore = usePortfolioStore()

const portfolioStatus = computed(() => portfolioStore.portfolioStatus || {})
const gridStrategy = computed(() => portfolioStore.gridStrategy || {})

const holdings = computed(() => [
  { name: '沪深300', percent: 20, target: 20, deviation: 2.1 },
  { name: '创业板', percent: 20, target: 20, deviation: -0.8 },
  { name: '中证500', percent: 15, target: 15, deviation: 1.2 },
  { name: '纳指100', percent: 20, target: 20, deviation: 4.2 },
  { name: '标普500', percent: 15, target: 15, deviation: 0.6 },
  { name: '国债 / 现金', percent: 10, target: 10, deviation: -7.3 }
])

const signals = computed(() => [
  { name: '阈值再平衡', desc: '最大偏离 4.2% · 纳指100', status: 'warn', statusText: '触发' },
  { name: '定时再平衡', desc: `${daysToRebalance.value} 天后执行`, status: 'idle', statusText: '待执行' },
  { name: '回撤预警', desc: `当前回撤 ${(portfolioStatus.value.drawdown || 12.5).toFixed(1)}%`, status: 'normal', statusText: '正常' },
  { name: '安全阀', desc: '三层机制待命', status: 'normal', statusText: '正常' },
  { name: '本金动用', desc: '严格锁定 · 无计划', status: 'idle', statusText: '禁用' }
])

const trades = [
  { asset: '沪深300ETF', date: '06-10', reason: '季度定投', amount: '¥12,500', type: 'buy' },
  { asset: '创业板ETF', date: '06-10', reason: '季度定投', amount: '¥12,500', type: 'buy' },
  { asset: '纳指100', date: '05-28', reason: '超额配置', amount: '¥8,320', type: 'sell' },
  { asset: '国债ETF', date: '05-28', reason: '补足配置', amount: '¥6,800', type: 'buy' }
]

const daysToRebalance = computed(() => 23)
const isRebalanceDay = computed(() => daysToRebalance.value === 0)
const totalReturnPct = 12.45
const cashRatio = computed(() => {
  const total = portfolioStatus.value.totalAssets || 354850
  const cash = portfolioStatus.value.cashBalance || 82450
  return ((cash / total) * 100).toFixed(1)
})

const riskClass = computed(() => {
  const d = portfolioStatus.value.drawdown || 12.5
  if (d > 25) return 'warn'
  return 'normal'
})

const riskLabel = computed(() => {
  const d = portfolioStatus.value.drawdown || 12.5
  if (d > 25) return '橙色预警'
  if (d > 15) return '黄色警戒'
  return '运行正常'
})

const gridChampion = computed(() => {
  const negatives = holdings.value.filter(h => (h.deviation || 0) < 0)
  if (negatives.length === 0) return '暂无'
  return negatives.reduce((a, b) => (a.deviation || 0) < (b.deviation || 0) ? a : b).name
})

const formatAmount = (n: number) => (n / 10000).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',')

const getStatus = (d: number) => {
  if (d > 3) return 'warn'
  if (d > 1.5) return 'notice'
  return 'normal'
}
</script>

<style scoped lang="scss">
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* ==================== 顶部资产卡片 ==================== */
.summary-row {
  display: grid;
  grid-template-columns: 1.4fr 1fr 1fr 1fr;
  gap: 16px;
}

.summary-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 20px;

  .label {
    font-size: 12.5px;
    color: #64748b;
    font-weight: 500;
    margin-bottom: 12px;
  }

  .value {
    font-size: 24px;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.02em;
    line-height: 1.15;

    &.warn { color: #dc2626; }
  }

  .delta {
    margin-top: 10px;
    font-size: 12.5px;
    font-weight: 600;

    &.up { color: #059669; }
    &.down { color: #dc2626; }
  }

  .sub {
    margin-top: 10px;
    font-size: 12px;
    color: #94a3b8;
  }

  &.main {
    .label { color: #475569; font-weight: 600; }
    .value { font-size: 30px; }
  }
}

/* ==================== 面板通用 ==================== */
.split-row {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 20px;
}

.panel {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  overflow: hidden;
}

.panel-head {
  padding: 18px 20px 14px;
  border-bottom: 1px solid #f1f5f9;
}

.panel-title {
  font-size: 15px;
  font-weight: 600;
  color: #0f172a;
  letter-spacing: -0.01em;
}

.panel-sub {
  font-size: 12px;
  color: #94a3b8;
  margin-top: 3px;
}

.panel-body {
  padding: 8px 20px 20px;

  &.compact { padding: 12px 20px 20px; }
}

/* ==================== 配置表 ==================== */
.holding-row {
  display: grid;
  grid-template-columns: 92px 1fr 56px 64px;
  align-items: center;
  gap: 14px;
  padding: 14px 0;
  border-bottom: 1px solid #f8fafc;

  &:last-child { border-bottom: none; }
}

.holding-name {
  font-size: 13.5px;
  font-weight: 500;
  color: #0f172a;
}

.holding-bar {
  position: relative;
  height: 8px;
  background: #f1f5f9;
  border-radius: 4px;
  overflow: visible;
}

.actual-bar {
  height: 100%;
  border-radius: 4px;
  background: #0f172a;
  transition: width 0.3s ease, background 0.3s ease;

  &.notice { background: #0ea5e9; }
  &.warn { background: #dc2626; }
}

.target-mark {
  position: absolute;
  top: -3px;
  width: 2px;
  height: 14px;
  background: #94a3b8;
  border-radius: 1px;
  transform: translateX(-50%);
  pointer-events: none;
}

.holding-target {
  font-size: 12.5px;
  color: #64748b;
  text-align: right;
}

.holding-deviation {
  font-size: 12.5px;
  font-weight: 600;
  text-align: right;

  &.normal { color: #64748b; }
  &.notice { color: #0284c7; }
  &.warn { color: #dc2626; }
}

/* ==================== 信号行 ==================== */
.signal-row {
  display: grid;
  grid-template-columns: 32px 1fr auto;
  align-items: center;
  gap: 14px;
  padding: 14px 0;
  border-bottom: 1px solid #f8fafc;

  &:last-child { border-bottom: none; }
}

.signal-level {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  color: #475569;
}

.signal-info {
  min-width: 0;
}

.signal-name {
  font-size: 13.5px;
  font-weight: 600;
  color: #0f172a;
}

.signal-desc {
  font-size: 12px;
  color: #94a3b8;
  margin-top: 2px;
}

.signal-tag {
  font-size: 11.5px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 999px;
  background: #f1f5f9;
  color: #475569;

  &.normal { background: #ecfdf5; color: #059669; }
  &.warn { background: #fef2f2; color: #dc2626; }
  &.idle { background: #f8fafc; color: #94a3b8; }
}

/* ==================== 网格指标 ==================== */
.grid-metrics {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0;
  background: #f8fafc;
  border-radius: 10px;
  padding: 18px 10px;
}

.grid-metric {
  text-align: center;
  border-right: 1px solid #e2e8f0;

  &:last-child { border-right: none; }
}

.metric-label {
  font-size: 11.5px;
  color: #94a3b8;
  margin-bottom: 8px;
}

.metric-value {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
  letter-spacing: -0.01em;

  &.positive { color: #059669; font-size: 15px; }
}

/* ==================== 最近交易 ==================== */
.trade-list { display: flex; flex-direction: column; }

.trade-row {
  display: grid;
  grid-template-columns: 36px 1fr auto;
  align-items: center;
  gap: 12px;
  padding: 12px 0;
  border-bottom: 1px solid #f8fafc;

  &:last-child { border-bottom: none; }
}

.trade-icon {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: #f1f5f9;
  color: #64748b;
  font-weight: 700;
  font-size: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;

  &.buy { background: #ecfdf5; color: #059669; }
  &.sell { background: #fef2f2; color: #dc2626; }
}

.trade-asset {
  font-size: 13.5px;
  font-weight: 600;
  color: #0f172a;
}

.trade-meta {
  font-size: 11.5px;
  color: #94a3b8;
  margin-top: 2px;
}

.trade-amount {
  font-size: 13.5px;
  font-weight: 600;
  color: #0f172a;
}

/* ==================== 响应式 ==================== */
@media (max-width: 1100px) {
  .summary-row { grid-template-columns: repeat(2, 1fr); }
  .split-row { grid-template-columns: 1fr; }
}

@media (max-width: 600px) {
  .summary-row { grid-template-columns: 1fr; }
  .holding-row { grid-template-columns: 70px 1fr 50px 50px; gap: 8px; }
  .grid-metrics { grid-template-columns: repeat(2, 1fr); gap: 12px 0; }
  .grid-metric:nth-child(2) { border-right: none; }
}
</style>
