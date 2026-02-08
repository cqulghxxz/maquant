<template>
  <div id="app">
    <!-- 主内容区域 -->
    <el-container class="app-container">
      <el-header class="header">
        <div class="header-content">
          <div class="header-left">
            <!-- 应用标题 -->
            <div class="app-title">
              <h1>MAQuant</h1>
              <span class="app-subtitle">进取型传子组合</span>
            </div>
          </div>
          
          <div class="header-center">
            <h1>{{ pageTitle }}</h1>
          </div>
          
          <div class="header-right">
            <!-- 顶部状态栏 -->
            <div class="header-stats">
              <span>总资产: {{ formatCurrency(portfolioStatus.totalAssets) }}</span>
              <span>现金: {{ formatCurrency(portfolioStatus.cashBalance) }}</span>
              <span>下次再平衡: {{ portfolioStatus.nextRebalanceDate }}</span>
            </div>
            
            <!-- 右上角悬浮式菜单按钮 -->
            <div class="floating-menu-btn" @click="toggleMenu">
              <el-icon><Menu /></el-icon>              
            </div>
          </div>
        </div>
      </el-header>

      <!-- 悬浮式下拉菜单 -->
      <transition name="slide-down">
        <div v-show="!isMenuCollapsed" class="floating-dropdown-menu">
          <el-menu
            :default-active="activeMenu"
            class="dropdown-menu"
            @select="handleMenuSelect"
            background-color="#ffffff"
            text-color="#606266"
            active-text-color="#1890ff"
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
        </div>
      </transition>

      <el-main class="main-content">
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { House, PieChart, Refresh, Histogram, Setting, Warning, Bell, Menu } from '@element-plus/icons-vue'
import { usePortfolioStore } from './stores/portfolio'

// 菜单折叠状态（默认折叠）
const isMenuCollapsed = ref(true)

// 切换菜单折叠状态
const toggleMenu = () => {
  isMenuCollapsed.value = !isMenuCollapsed.value
}

// 点击页面其他地方关闭菜单
const closeMenu = (event: MouseEvent) => {
  const target = event.target as HTMLElement
  if (!target.closest('.floating-menu-btn') && !target.closest('.floating-dropdown-menu')) {
    isMenuCollapsed.value = true
  }
}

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
  isMenuCollapsed.value = true // 选择后自动关闭菜单
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

onMounted(() => {
  portfolioStore.fetchPortfolioStatus()
  // 添加全局点击事件监听
  document.addEventListener('click', closeMenu)
})

onUnmounted(() => {
  // 移除事件监听
  document.removeEventListener('click', closeMenu)
})
</script>

<style scoped lang="scss">
.app-container {
  height: 100vh;
  
  /* 下拉菜单动画 */
  .slide-down-enter-active, .slide-down-leave-active {
    transition: all 0.3s ease;
    transform-origin: top center;
  }
  
  .slide-down-enter-from {
    opacity: 0;
    transform: translateY(-10px) scaleY(0.9);
  }
  
  .slide-down-leave-to {
    opacity: 0;
    transform: translateY(-10px) scaleY(0.9);
  }
  
  .header {
    background-color: #ffffff;
    border-bottom: 1px solid #f0f0f0;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
    height: 60px;
    padding: 0 20px;
    
    .header-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      height: 100%;
      position: relative;
      
      .header-left {
        display: flex;
        align-items: center;
        
        .app-title {
          display: flex;
          flex-direction: column;
          align-items: flex-start;
          
          h1 {
            margin: 0;
            font-size: 18px;
            font-weight: 600;
            color: #1890ff;
            line-height: 1.2;
          }
          
          .app-subtitle {
            font-size: 12px;
            color: #8c8c8c;
            margin-top: 2px;
          }
        }
      }
      
      .header-center {
        flex: 1;
        text-align: center;
        
        h1 {
          margin: 0;
          font-size: 18px;
          font-weight: 600;
          color: #262626;
        }
      }
      
      .header-right {
        display: flex;
        align-items: center;
        gap: 24px;
        
        .header-stats {
          display: flex;
          gap: 24px;
          
          span {
            font-size: 14px;
            font-weight: 500;
            color: #595959;
            white-space: nowrap;
          }
        }
        
        .floating-menu-btn {
          display: flex;
          align-items: center;
          gap: 6px;
          color: #1890ff;
          cursor: pointer;
          padding: 8px 16px;
          border-radius: 6px;
          background-color: #f0f8ff;
          border: 1px solid #1890ff;
          transition: all 0.3s ease;
          position: relative;
          z-index: 1001; /* 确保按钮在菜单上方 */
          
          &:hover {
            background-color: #1890ff;
            color: white;
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(24, 144, 255, 0.3);
          }
          
          .el-icon {
            font-size: 18px;
          }
          
          span {
            font-size: 14px;
            font-weight: 500;
          }
        }
      }
    }
  }
  
  /* 悬浮式下拉菜单 */
  .floating-dropdown-menu {
    position: absolute;
    top: 70px; /* 距离顶部状态栏的距离 */
    right: 20px;
    width: 240px;
    background-color: #ffffff;
    border-radius: 8px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
    z-index: 1000;
    border: 1px solid #e8e8e8;
    
    .dropdown-menu {
      border: none;
      border-radius: 8px;
      
      :deep(.el-menu-item) {
        height: 44px;
        line-height: 44px;
        font-size: 14px;
        transition: all 0.2s ease;
        
        &.is-active {
          background-color: #ecf5ff !important;
          color: #1890ff !important;
          font-weight: 500;
        }
        
        &:hover {
          background-color: #f5f7fa !important;
          color: #1890ff !important;
        }
        
        .el-icon {
          margin-right: 10px;
          font-size: 16px;
        }
      }
      
      :deep(.el-sub-menu) {
        .el-sub-menu__title {
          height: 44px;
          line-height: 44px;
          font-size: 14px;
          transition: all 0.2s ease;
          
          &:hover {
            background-color: #f5f7fa !important;
            color: #1890ff !important;
          }
          
          .el-icon {
            margin-right: 10px;
            font-size: 16px;
          }
        }
        
        /* 二级菜单样式 */
        .el-menu {
          background-color: #ffffff !important;
          border: none;
          border-radius: 4px;
          box-shadow: none;
          
          .el-menu-item {
            padding-left: 50px !important;
            height: 40px;
            line-height: 40px;
            font-size: 13px;
            
            &:hover {
              background-color: #f5f7fa !important;
              color: #1890ff !important;
            }
            
            &.is-active {
              background-color: #ecf5ff !important;
              color: #1890ff !important;
            }
          }
        }
      }
    }
  }
  
  .main-content {
    padding: 20px;
    background-color: #fafafa;
    height: calc(100vh - 60px);
    overflow-y: auto;
  }
}
</style>