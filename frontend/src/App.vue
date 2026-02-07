<template>
  <div id="app">
    <el-container class="app-container">
      <!-- 侧边栏导航 -->
      <el-aside width="250px" class="sidebar">
        <div class="logo">
          <h2>MAQuant</h2>
          <span>进取型传子组合</span>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="sidebar-menu"
          @select="handleMenuSelect"
          background-color="transparent"
          text-color="white"
          active-text-color="white"
          unique-opened
        >
          <!-- 1. 组合概览（起点） -->
          <el-menu-item index="dashboard">
            <el-icon><House /></el-icon>
            <span>组合概览</span>
          </el-menu-item>
          
          <!-- 2. 投资配置（基础设定） -->
          <el-sub-menu index="investment-config">
            <template #title>
              <el-icon><PieChart /></el-icon>
              <span>投资配置</span>
            </template>
            <el-menu-item index="portfolio">战略资产配置</el-menu-item>
            <el-menu-item index="settings">组合基本参数</el-menu-item>
            <el-menu-item index="evaluation">核心投资原则</el-menu-item>
          </el-sub-menu>
          
          <!-- 3. 投资策略（执行机制） -->
          <el-sub-menu index="investment-strategy">
            <template #title>
              <el-icon><Refresh /></el-icon>
              <span>投资策略</span>
            </template>
            <el-menu-item index="rebalance">再平衡策略</el-menu-item>
            <el-menu-item index="grid">网格策略</el-menu-item>
            <el-menu-item index="dividend">股息策略</el-menu-item>
          </el-sub-menu>
          
          <!-- 4. 风险管理（安全保障） -->
          <el-sub-menu index="risk-management">
            <template #title>
              <el-icon><Warning /></el-icon>
              <span>风险管理</span>
            </template>
            <el-menu-item index="risk">风险监控</el-menu-item>
            <el-menu-item index="emergency-fund">应急资金</el-menu-item>
          </el-sub-menu>
          
          <!-- 5. 信号管理（执行触发） -->
          <el-sub-menu index="signal-management">
            <template #title>
              <el-icon><Bell /></el-icon>
              <span>信号管理</span>
            </template>
            <el-menu-item index="operation">交易信号</el-menu-item>
            <el-menu-item index="warning-signal">警告信号</el-menu-item>
            <el-menu-item index="alert-signal">报警信号</el-menu-item>
            <el-menu-item index="signal-priority">信号等级</el-menu-item>
          </el-sub-menu>
          
          <!-- 6. 交易历史（结果记录） -->
          <el-menu-item index="history">
            <el-icon><Histogram /></el-icon>
            <span>交易历史</span>
          </el-menu-item>
          
          <!-- 7. 系统管理（后台支持） -->
          <el-sub-menu index="system-management">
            <template #title>
              <el-icon><Setting /></el-icon>
              <span>系统管理</span>
            </template>
            <el-menu-item index="wechat-push">微信推送</el-menu-item>
            <el-menu-item index="inheritance">资产传承</el-menu-item>
            <el-menu-item index="sub-strategy">附属策略</el-menu-item>
          </el-sub-menu>
        </el-menu>
      </el-aside>

      <!-- 主内容区域 -->
      <el-container>
        <el-header class="header">
          <div class="header-content">
            <h1>{{ pageTitle }}</h1>
            <div class="header-stats">
              <span>总资产: {{ formatCurrency(portfolioStatus.totalAssets) }}</span>
              <span>现金: {{ formatCurrency(portfolioStatus.cashBalance) }}</span>
              <span>下次再平衡: {{ portfolioStatus.nextRebalanceDate }}</span>
            </div>
          </div>
        </el-header>

        <el-main class="main-content">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { House, PieChart, Refresh, Grid, Histogram, Setting, Warning, ChatDotRound, Operation, TrendCharts, User, Rank, Money, Coin } from '@element-plus/icons-vue'
import { usePortfolioStore } from './stores/portfolio'

const route = useRoute()
const router = useRouter()
const portfolioStore = usePortfolioStore()

const activeMenu = computed(() => route.name as string)

const pageTitle = computed(() => {
  const titles: Record<string, string> = {
    dashboard: '组合概览',
    portfolio: '战略资产配置',
    settings: '组合基本参数',
    evaluation: '核心投资原则',
    operation: '交易信号',
    'warning-signal': '警告信号',
    'alert-signal': '报警信号',
    rebalance: '再平衡策略',
    grid: '网格策略',
    dividend: '股息策略',
    risk: '风险监控',
    'emergency-fund': '应急资金',
    'signal-priority': '信号等级',
    'wechat-push': '微信推送',
    inheritance: '资产传承',
    'sub-strategy': '附属策略',
    history: '交易历史'
  }
  return titles[route.name as string] || 'MAQuant'
})

const portfolioStatus = computed(() => portfolioStore.portfolioStatus)

const handleMenuSelect = (key: string) => {
  router.push({ name: key })
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

onMounted(() => {
  portfolioStore.fetchPortfolioStatus()
})
</script>

<style scoped lang="scss">
.app-container {
  height: 100vh;
  
  .sidebar {
    background-color: #001529;
    color: white;
    
    .logo {
      padding: 20px;
      text-align: center;
      border-bottom: 1px solid #303030;
      
      h2 {
        margin: 0;
        color: #1890ff;
      }
      
      span {
        font-size: 12px;
        color: #8c8c8c;
      }
    }
    
    .sidebar-menu {
      border: none;
      background-color: transparent;
      
      :deep(.el-menu-item) {
        color: #bfbfbf;
        
        &.is-active {
          background-color: #1890ff;
          color: white;
        }
        
        &:hover {
          background-color: #1890ff;
          color: white;
        }
      }
    }
  }
  
  .header {
    background-color: #f5f5f5;
    border-bottom: 1px solid #e8e8e8;
    
    .header-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      height: 100%;
      
      h1 {
        margin: 0;
        color: #262626;
      }
      
      .header-stats {
        display: flex;
        gap: 30px;
        
        span {
          font-weight: 500;
          color: #595959;
        }
      }
    }
  }
  
  .main-content {
    padding: 20px;
    background-color: #fafafa;
  }
}
</style>