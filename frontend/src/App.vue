<template>
  <div id="app">
    <!-- 移动端遮罩层 -->
    <div 
      v-if="showMobileOverlay" 
      class="mobile-overlay"
      @click="closeMobileSidebar"
    ></div>
    
    <!-- 移动端顶部栏 -->
    <div class="mobile-header" v-if="isMobile">
      <div class="mobile-header-content">
        <div class="mobile-header-left">
          <div class="mobile-logo" @click="toggleMobileSidebar">
            <div class="mobile-logo-icon">M</div>
            <span class="mobile-logo-text">MAQuant</span>
          </div>
        </div>
        <div class="mobile-header-right">
          <el-badge :value="totalAlerts" :hidden="totalAlerts === 0" class="mobile-badge">
            <el-icon class="mobile-icon" @click="showNotifications">
              <Bell />
            </el-icon>
          </el-badge>
          <el-icon class="mobile-icon" @click="toggleUserMenu">
            <User />
          </el-icon>
        </div>
      </div>
      <!-- 移动端用户菜单 -->
      <div v-if="showUserMenu" class="mobile-user-menu">
        <div class="user-menu-item" @click="handleUserCommand('profile')">
          <el-icon><User /></el-icon>
          <span>个人资料</span>
        </div>
        <div class="user-menu-item" @click="handleUserCommand('settings')">
          <el-icon><Setting /></el-icon>
          <span>系统设置</span>
        </div>
        <div class="user-menu-divider"></div>
        <div class="user-menu-item logout" @click="handleUserCommand('logout')">
          <el-icon><SwitchButton /></el-icon>
          <span>退出登录</span>
        </div>
      </div>
    </div>

    <el-container class="app-container">
      <!-- 深色侧边栏 - 移动端优化 -->
      <el-aside 
        :width="getSidebarWidth" 
        class="dark-sidebar"
        :class="{ 
          'mobile-sidebar': isMobile,
          'mobile-sidebar-open': showMobileSidebar
        }"
      >
        <!-- 侧边栏顶部Logo区域 -->
        <div class="sidebar-header" @click="toggleSidebar">
          <div class="logo-container">
            <div class="logo">
              <div class="logo-icon-wrapper">
                <span class="logo-icon">M</span>
                <div class="logo-glow"></div>
              </div>
              <transition name="fade">
                <div v-show="!isCollapsed" class="logo-text">
                  <span class="logo-main">MAQuant</span>
                  <span class="logo-sub">量化投资系统</span>
                </div>
              </transition>
            </div>
            <el-icon class="collapse-btn" :class="{ 'is-collapsed': isCollapsed }">
              <component :is="isCollapsed ? 'Expand' : 'Fold'" />
            </el-icon>
          </div>
        </div>

        <!-- 导航菜单区域 -->
        <div class="menu-wrapper">
          <el-menu
            :default-active="activeMenu"
            class="dark-menu"
            :collapse="isCollapsed && !isMobile"
            :collapse-transition="false"
            @select="handleMenuSelect"
            :unique-opened="true"
            background-color="#1a1d29"
            text-color="rgba(255, 255, 255, 0.8)"
            active-text-color="#ffffff"
          >
            <!-- 1. 组合概览 -->
            <el-menu-item index="dashboard">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><House /></el-icon>
                  </div>
                  <span>组合概览</span>
                  <div class="menu-indicator" v-if="activeMenu === 'dashboard'"></div>
                </div>
              </template>
            </el-menu-item>

            <!-- 2. 投资配置 -->
            <el-sub-menu index="investment-config">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><PieChart /></el-icon>
                  </div>
                  <span>投资配置</span>
                  <div class="menu-badge" v-if="hasInvestmentConfigAlerts">1</div>
                </div>
              </template>
              <el-menu-item index="portfolio">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>战略资产配置</span>
                </div>
              </el-menu-item>
              <el-menu-item index="settings">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>组合基本参数</span>
                </div>
              </el-menu-item>
              <el-menu-item index="evaluation">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>核心投资原则</span>
                </div>
              </el-menu-item>
            </el-sub-menu>

            <!-- 3. 投资策略 -->
            <el-sub-menu index="investment-strategy">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><Refresh /></el-icon>
                  </div>
                  <span>投资策略</span>
                </div>
              </template>
              <el-menu-item index="rebalance">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>再平衡策略</span>
                </div>
              </el-menu-item>
              <el-menu-item index="grid">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>网格策略</span>
                </div>
              </el-menu-item>
              <el-menu-item index="dividend">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>股息策略</span>
                </div>
              </el-menu-item>
            </el-sub-menu>

            <!-- 4. 风险管理 -->
            <el-sub-menu index="risk-management">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><Warning /></el-icon>
                  </div>
                  <span>风险管理</span>
                </div>
              </template>
              <el-menu-item index="risk">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>风险监控</span>
                </div>
              </el-menu-item>
              <el-menu-item index="emergency-fund">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>应急资金</span>
                </div>
              </el-menu-item>
            </el-sub-menu>

            <!-- 5. 信号管理 -->
            <el-sub-menu index="signal-management">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><Bell /></el-icon>
                  </div>
                  <span>信号管理</span>
                  <div class="menu-badge warning" v-if="signalAlertCount > 0">{{ signalAlertCount }}</div>
                </div>
              </template>
              <el-menu-item index="operation">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>交易信号</span>
                  <div class="submenu-badge" v-if="operationAlertCount > 0">{{ operationAlertCount }}</div>
                </div>
              </el-menu-item>
              <el-menu-item index="warning-signal">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>警告信号</span>
                  <div class="submenu-badge warning" v-if="warningAlertCount > 0">{{ warningAlertCount }}</div>
                </div>
              </el-menu-item>
              <el-menu-item index="alert-signal">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>报警信号</span>
                </div>
              </el-menu-item>
              <el-menu-item index="signal-priority">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>信号等级</span>
                </div>
              </el-menu-item>
            </el-sub-menu>

            <!-- 6. 交易历史 -->
            <el-menu-item index="history">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><Histogram /></el-icon>
                  </div>
                  <span>交易历史</span>
                  <div class="menu-indicator" v-if="activeMenu === 'history'"></div>
                </div>
              </template>
            </el-menu-item>

            <!-- 7. 系统管理 -->
            <el-sub-menu index="system-management">
              <template #title>
                <div class="menu-item">
                  <div class="menu-icon-wrapper">
                    <el-icon><Setting /></el-icon>
                  </div>
                  <span>系统管理</span>
                </div>
              </template>
              <el-menu-item index="wechat-push">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>微信推送</span>
                </div>
              </el-menu-item>
              <el-menu-item index="inheritance">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>资产传承</span>
                </div>
              </el-menu-item>
              <el-menu-item index="sub-strategy">
                <div class="submenu-item">
                  <div class="submenu-dot"></div>
                  <span>附属策略</span>
                </div>
              </el-menu-item>
            </el-sub-menu>
          </el-menu>
        </div>

        <!-- 固定在底部的系统信息 -->
        <div class="fixed-system-info" v-if="!isCollapsed || isMobile">
          <div class="system-info">
            <!-- 系统状态和运行时间 -->
            <div class="system-status">
              <div class="status-item">
                <div class="status-dot active"></div>
                <span class="status-text">系统信息</span>
              </div>
              <div class="runtime-info">
                <div class="runtime-item">
                  <span class="runtime-label">运行时间</span>
                  <span class="runtime-value">{{ systemRuntime }}</span>
                </div>
              </div>
            </div>
            
            <!-- 系统基础数据 -->
            <div class="system-basics">
              <div class="basic-item">
                <span class="basic-label">初始金额</span>
                <span class="basic-value">{{ formatCurrency(systemInfo.initialAmount) }}</span>
              </div>
              <div class="basic-item">
                <span class="basic-label">季度定投</span>
                <span class="basic-value">{{ formatCurrency(systemInfo.quarterlyInvestment) }}</span>
              </div>
              <div class="basic-item">
                <span class="basic-label">启动时间</span>
                <span class="basic-value date">{{ systemInfo.startDate }}</span>
              </div>
            </div>
          </div>
        </div>
      </el-aside>

      <!-- 主内容区域 -->
      <el-container>
        <el-header class="main-header" v-if="!isMobile">
          <div class="header-content">
            <div class="breadcrumb">
              <el-breadcrumb separator="/">
                <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
                <el-breadcrumb-item>{{ pageTitle }}</el-breadcrumb-item>
              </el-breadcrumb>
            </div>
            <div class="header-right">              
              <div class="user-info">
                <div class="user-avatar">
                  <el-avatar :size="32" src="https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png" />
                </div>
                <div class="user-detail">
                  <span class="user-name">管理员</span>
                  <span class="user-role">量化投资师</span>
                </div>
                <el-dropdown @command="handleUserCommand">
                  <el-icon class="more-btn"><ArrowDown /></el-icon>
                  <template #dropdown>
                    <el-dropdown-menu>
                      <el-dropdown-item command="profile">个人资料</el-dropdown-item>
                      <el-dropdown-item command="settings">系统设置</el-dropdown-item>
                      <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
                    </el-dropdown-menu>
                  </template>
                </el-dropdown>
              </div>
            </div>
          </div>
        </el-header>

        <el-main class="main-content">
          <router-view />
        </el-main>
        
        <!-- 版权页脚 -->
        <el-footer class="app-footer" height="40px">
          <div class="footer-content">
            <span class="copyright">2025 MAQuant 量化投资系统 版权所有</span>
          </div>
        </el-footer>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { 
  House, PieChart, Refresh, Histogram, Setting, 
  Warning, Bell, Expand, Fold, ArrowDown,
  User, SwitchButton
} from '@element-plus/icons-vue'
import { usePortfolioStore } from './stores/portfolio'

const route = useRoute()
const router = useRouter()
const portfolioStore = usePortfolioStore()

// 响应式状态
const isMobile = ref(false)
const windowWidth = ref(window.innerWidth)
const showMobileSidebar = ref(false)
const showUserMenu = ref(false)

// 侧边栏折叠状态
const isCollapsed = ref(false)

// 模拟的警报数据
const hasInvestmentConfigAlerts = ref(false)
const signalAlertCount = ref(2)
const operationAlertCount = ref(1)
const warningAlertCount = ref(1)

// 系统基础信息
const systemInfo = ref({
  initialAmount: 300000, // 初始金额
  quarterlyInvestment: 7500, // 季度定投
  startDate: '2025.10.09', // 系统开始时间
})

// 计算侧边栏宽度
const getSidebarWidth = computed(() => {
  if (isMobile.value) {
    return '280px'
  }
  return isCollapsed.value ? '64px' : '240px'
})

// 计算移动端遮罩显示
const showMobileOverlay = computed(() => {
  return isMobile.value && showMobileSidebar.value
})

// 监听窗口大小变化
const handleResize = () => {
  windowWidth.value = window.innerWidth
  isMobile.value = windowWidth.value <= 768
  
  // 移动端自动隐藏侧边栏
  if (!isMobile.value) {
    showMobileSidebar.value = false
  }
}

// 计算系统运行天数
const systemRuntimeDays = computed(() => {
  const startDate = new Date('2025-10-09')
  const now = new Date()
  const diffTime = Math.abs(now.getTime() - startDate.getTime())
  return Math.ceil(diffTime / (1000 * 60 * 60 * 24))
})

// 计算系统运行时间（年-月-天）
const systemRuntime = computed(() => {
  const startDate = new Date('2025-10-09')
  const now = new Date()
  
  let years = now.getFullYear() - startDate.getFullYear()
  let months = now.getMonth() - startDate.getMonth()
  let days = now.getDate() - startDate.getDate()
  
  // 调整月份和天数
  if (days < 0) {
    months -= 1
    days += new Date(now.getFullYear(), now.getMonth(), 0).getDate()
  }
  
  if (months < 0) {
    years -= 1
    months += 12
  }
  
  if (years > 0) {
    return `${years}年${months}月${days}天`
  } else if (months > 0) {
    return `${months}月${days}天`
  } else {
    return `${days}天`
  }
})

// 计算总警报数
const totalAlerts = computed(() => {
  return signalAlertCount.value
})

// 切换侧边栏折叠
const toggleSidebar = () => {
  if (isMobile.value) {
    showMobileSidebar.value = !showMobileSidebar.value
  } else {
    isCollapsed.value = !isCollapsed.value
  }
}

// 切换移动端侧边栏
const toggleMobileSidebar = () => {
  showMobileSidebar.value = !showMobileSidebar.value
}

// 关闭移动端侧边栏
const closeMobileSidebar = () => {
  showMobileSidebar.value = false
}

// 切换用户菜单
const toggleUserMenu = () => {
  showUserMenu.value = !showUserMenu.value
}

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

const handleMenuSelect = (key: string) => {
  router.push({ name: key })
  // 移动端选择菜单后自动关闭侧边栏
  if (isMobile.value) {
    showMobileSidebar.value = false
  }
}

const handleUserCommand = (command: string) => {
  switch (command) {
    case 'profile':
      console.log('打开个人资料')
      break
    case 'settings':
      console.log('打开系统设置')
      break
    case 'logout':
      console.log('用户登出')
      // 这里添加实际的登出逻辑
      break
  }
  // 关闭用户菜单
  showUserMenu.value = false
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

const refreshData = () => {
  portfolioStore.fetchPortfolioStatus()
  // 模拟刷新后重置一些警报
  signalAlertCount.value = Math.max(0, signalAlertCount.value - 1)
  operationAlertCount.value = Math.max(0, operationAlertCount.value - 1)
}

const showNotifications = () => {
  console.log('显示通知面板')
  // 这里可以显示通知对话框
}

onMounted(() => {
  // 初始化响应式检测
  handleResize()
  window.addEventListener('resize', handleResize)
  
  portfolioStore.fetchPortfolioStatus()
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
})
</script>

<style scoped lang="scss">
#app {
  height: 100vh;
  overflow: hidden;
}

.app-container {
  height: 100vh;
}

/* 移动端遮罩 */
.mobile-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  z-index: 999;
  animation: fadeIn 0.3s ease;
}

/* 移动端顶部栏 */
.mobile-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 56px;
  background: #ffffff;
  border-bottom: 1px solid #e5e7eb;
  z-index: 1000;
  padding: 0 16px;
  display: none;

  .mobile-header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 100%;
  }

  .mobile-header-left {
    display: flex;
    align-items: center;
    gap: 12px;

    .mobile-logo {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;

      .mobile-logo-icon {
        width: 32px;
        height: 32px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 6px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 16px;
      }

      .mobile-logo-text {
        font-size: 16px;
        font-weight: 600;
        color: #1f2937;
      }
    }
  }

  .mobile-header-right {
    display: flex;
    align-items: center;
    gap: 16px;

    .mobile-icon {
      font-size: 20px;
      color: #6b7280;
      cursor: pointer;
      padding: 8px;
      
      &:hover {
        color: #374151;
        background: #f3f4f6;
        border-radius: 8px;
      }
    }

    .mobile-badge {
      :deep(.el-badge__content) {
        transform: scale(0.8);
        transform-origin: top right;
      }
    }
  }
}

/* 移动端用户菜单 */
.mobile-user-menu {
  position: absolute;
  top: 100%;
  right: 16px;
  background: #ffffff;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  min-width: 180px;
  z-index: 1001;
  overflow: hidden;
  animation: slideDown 0.3s ease;

  .user-menu-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 16px;
    cursor: pointer;
    transition: background-color 0.2s ease;
    font-size: 14px;
    color: #374151;

    &:hover {
      background-color: #f3f4f6;
    }

    .el-icon {
      font-size: 16px;
      color: #6b7280;
    }

    &.logout {
      color: #ef4444;
      
      .el-icon {
        color: #ef4444;
      }
    }
  }

  .user-menu-divider {
    height: 1px;
    background: #e5e7eb;
    margin: 4px 0;
  }
}

/* 深色侧边栏样式 - 移动端优化 */
.dark-sidebar {
  background: linear-gradient(180deg, #1a1d29 0%, #0f111a 100%);
  border-right: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow: 4px 0 20px rgba(0, 0, 0, 0.3);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  z-index: 1000;

  /* 移动端侧边栏样式 */
  &.mobile-sidebar {
    position: fixed;
    left: -280px;
    top: 0;
    bottom: 0;
    width: 280px;
    transition: left 0.3s ease;
    z-index: 1000;

    &.mobile-sidebar-open {
      left: 0;
    }

    .menu-wrapper {
      padding-top: 0;
    }
  }

  .sidebar-header {
    padding: 20px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    cursor: pointer;
    transition: background-color 0.3s ease;
    flex-shrink: 0;
    
    &:hover {
      background-color: rgba(255, 255, 255, 0.05);
    }

    .logo-container {
      display: flex;
      align-items: center;
      justify-content: space-between;
      min-height: 40px;

      .logo {
        display: flex;
        align-items: center;
        gap: 12px;

        .logo-icon-wrapper {
          position: relative;
          width: 36px;
          height: 36px;
          flex-shrink: 0;

          .logo-icon {
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 18px;
            position: relative;
            z-index: 1;
          }

          .logo-glow {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 44px;
            height: 44px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
            filter: blur(8px);
            opacity: 0.6;
            animation: pulse 2s infinite;
          }
        }

        .logo-text {
          display: flex;
          flex-direction: column;
          gap: 2px;
          overflow: hidden;

          .logo-main {
            font-size: 15px;
            font-weight: 600;
            color: white;
            white-space: nowrap;
          }

          .logo-sub {
            font-size: 11px;
            color: rgba(255, 255, 255, 0.6);
            white-space: nowrap;
          }
        }
      }

      .collapse-btn {
        color: rgba(255, 255, 255, 0.6);
        font-size: 16px;
        cursor: pointer;
        transition: all 0.3s ease;
        flex-shrink: 0;
        
        &:hover {
          color: white;
          transform: scale(1.1);
        }
        
        &.is-collapsed {
          transform: rotate(180deg);
        }
      }
    }
  }

  /* 菜单包装器 - 可滚动 */
  .menu-wrapper {
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    padding-bottom: 20px;

    /* 深色导航菜单 - 调整宽度 */
    .dark-menu {
      border: none;
      padding: 12px 0;
      width: 100%;

      /* 手风琴模式优化 */
      :deep(.el-sub-menu) {
        &.is-opened {
          > .el-sub-menu__title {
            background-color: rgba(255, 255, 255, 0.05) !important;
            
            .menu-item {
              .menu-icon-wrapper {
                background: rgba(102, 126, 234, 0.3);
                
                .el-icon {
                  color: white;
                }
              }
              
              span {
                color: white;
                font-weight: 500;
              }
            }
          }
        }
      }

      :deep(.el-menu-item),
      :deep(.el-sub-menu__title) {
        height: 44px;
        line-height: 44px;
        padding: 0 16px !important;
        transition: all 0.3s ease;
        margin: 2px 0;
        border-radius: 0;

        &:hover {
          background-color: rgba(255, 255, 255, 0.05) !important;
          color: white !important;
          
          .menu-item {
            .menu-icon-wrapper {
              background: rgba(102, 126, 234, 0.2);
              
              .el-icon {
                color: white;
              }
            }
          }
        }

        &.is-active {
          background: linear-gradient(90deg, rgba(102, 126, 234, 0.2) 0%, rgba(102, 126, 234, 0.1) 100%) !important;
          position: relative;

          &::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 3px;
            background: linear-gradient(to bottom, #667eea, #764ba2);
          }

          .menu-item {
            .menu-icon-wrapper {
              background: rgba(102, 126, 234, 0.3);
              
              .el-icon {
                color: white;
              }
            }
          }
        }

        .menu-item {
          display: flex;
          align-items: center;
          gap: 10px;
          height: 100%;
          width: 100%;
          position: relative;

          .menu-icon-wrapper {
            width: 30px;
            height: 30px;
            border-radius: 6px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255, 255, 255, 0.1);
            flex-shrink: 0;
            transition: all 0.3s ease;

            .el-icon {
              font-size: 15px;
              color: rgba(255, 255, 255, 0.8);
              transition: color 0.3s ease;
            }
          }

          span {
            font-size: 13px;
            font-weight: 500;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            flex: 1;
          }

          .menu-indicator {
            width: 5px;
            height: 5px;
            background: #667eea;
            border-radius: 50%;
            margin-left: 6px;
            box-shadow: 0 0 6px rgba(102, 126, 234, 0.8);
          }

          .menu-badge {
            min-width: 16px;
            height: 16px;
            padding: 0 3px;
            background: #ef4444;
            color: white;
            font-size: 10px;
            font-weight: 600;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-left: auto;
            margin-right: 20px;
            position: relative;
            z-index: 1;

            &.warning {
              background: #f59e0b;
            }
          }
        }
      }

      /* 二级菜单 - 调整宽度 */
      :deep(.el-menu) {
        background-color: rgba(0, 0, 0, 0.2) !important;
        
        .el-menu-item {
          padding-left: 56px !important;
          height: 36px;
          line-height: 36px;
          background-color: transparent !important;

          &:hover {
            background-color: rgba(255, 255, 255, 0.05) !important;
          }

          &.is-active {
            background: linear-gradient(90deg, rgba(102, 126, 234, 0.15) 0%, rgba(102, 126, 234, 0.05) 100%) !important;

            .submenu-item {
              .submenu-dot {
                background: #667eea;
                box-shadow: 0 0 6px rgba(102, 126, 234, 0.8);
              }

              span {
                color: white;
                font-weight: 500;
              }
            }
          }

          .submenu-item {
            display: flex;
            align-items: center;
            gap: 10px;

            .submenu-dot {
              width: 4px;
              height: 4px;
              background-color: rgba(255, 255, 255, 0.4);
              border-radius: 50%;
              flex-shrink: 0;
              transition: all 0.3s ease;
            }

            span {
              font-size: 12px;
              color: rgba(255, 255, 255, 0.7);
              transition: all 0.3s ease;
              flex: 1;
            }

            .submenu-badge {
              min-width: 14px;
              height: 14px;
              padding: 0 3px;
              background: #ef4444;
              color: white;
              font-size: 9px;
              font-weight: 600;
              border-radius: 7px;
              display: flex;
              align-items: center;
              justify-content: center;
              margin-left: auto;
              margin-right: 8px;
              position: relative;
              z-index: 1;

              &.warning {
                background: #f59e0b;
              }
            }
          }
        }
      }
    }
  }

  /* 固定在底部的系统信息 */
  .fixed-system-info {
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(0, 0, 0, 0.2);
    flex-shrink: 0;

    .system-info {
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      
      /* 系统状态和运行时间 */
      .system-status {
        display: flex;
        flex-direction: column;
        gap: 8px;
        
        .status-item {
          display: flex;
          align-items: center;
          gap: 6px;
          
          .status-dot {
            width: 6px;
            height: 6px;
            background: #10b981;
            border-radius: 50%;
            
            &.active {
              animation: pulse 2s infinite;
            }
          }
          
          .status-text {
            font-size: 12px;
            color: rgba(255, 255, 255, 0.8);
            font-weight: 500;
          }
        }
        
        .runtime-info {
          .runtime-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            
            .runtime-label {
              font-size: 11px;
              color: rgba(255, 255, 255, 0.6);
            }
            
            .runtime-value {
              font-size: 11px;
              color: rgba(255, 255, 255, 0.9);
              font-weight: 500;
            }
          }
        }
      }
      
      /* 系统基础数据 */
      .system-basics {
        display: flex;
        flex-direction: column;
        gap: 10px;
        
        .basic-item {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 4px 0;
          border-bottom: 1px solid rgba(255, 255, 255, 0.05);
          
          &:last-child {
            border-bottom: none;
            padding-bottom: 0;
          }
          
          .basic-label {
            font-size: 11px;
            color: rgba(255, 255, 255, 0.6);
            white-space: nowrap;
          }
          
          .basic-value {
            font-size: 12px;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 500;
            text-align: right;
            white-space: nowrap;
            
            &.date {
              color: #667eea;
              font-size: 11px;
            }
          }
        }
      }
    }
  }
}

/* 主内容区域 */
.main-header {
  height: 56px;
  background: #f8fafc;
  border-bottom: 1px solid #e2e8f0;
  padding: 0 20px;
  display: flex;
  align-items: center;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);

  .header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;

    .breadcrumb {
      :deep(.el-breadcrumb) {
        font-size: 14px;
        
        .el-breadcrumb__inner {
          color: #64748b;
          
          &.is-link {
            color: #334155;
            font-weight: 500;
            
            &:hover {
              color: #0ea5e9;
            }
          }
        }
      }
    }

    .header-right {
      display: flex;
      align-items: center;
      gap: 20px;

      .user-info {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 4px 8px;
        border-radius: 8px;
        transition: all 0.3s ease;
        cursor: pointer;

        &:hover {
          background: #f1f5f9
        }

        .user-avatar {
          .el-avatar {
            border: 2px solid #f3f4f6;
          }
        }

        .user-detail {
          display: flex;
          flex-direction: column;
          gap: 1px;

          .user-name {
            font-size: 13px;
            font-weight: 500;
            color: #1e293b;
            white-space: nowrap;
          }

          .user-role {
            font-size: 10px;
            color: #64748b;
            white-space: nowrap;
          }
        }

        .more-btn {
          color: #64748b;
          font-size: 14px;
          cursor: pointer;
          transition: color 0.3s ease;
          
          &:hover {
            color: #0ea5e9;
          }
        }
      }
    }
  }
}

.main-content {
  padding: 0;
  background: #f9fafb;
  overflow-y: auto;
  
  /* 移动端适配 */
  &.mobile-content {
    margin-top: 56px;
    height: calc(100vh - 56px);
  }
}

/* 动画效果 */
@keyframes pulse {
  0%, 100% {
    opacity: 0.6;
  }
  50% {
    opacity: 1;
  }
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* 侧边栏滚动条样式 */
.menu-wrapper::-webkit-scrollbar {
  width: 4px;
}

.menu-wrapper::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
}

.menu-wrapper::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.2);
  border-radius: 2px;
}

.menu-wrapper::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.3);
}

/* 响应式设计 */
/* 移动端 (768px以下) */
@media (max-width: 768px) {
  .mobile-header {
    display: block !important;
  }
  
  .main-header {
    display: none !important;
  }
  
  .app-container {
    margin-top: 56px;
  }
  
  .main-content {
    margin-top: 56px;
    height: calc(100vh - 56px) !important;
    padding: 16px !important;
  }
  
  /* 移动端内容区域优化 */
  .el-main {
    padding: 16px !important;
  }
  
  /* 移动端字体大小调整 */
  .dark-sidebar {
    .menu-wrapper {
      .dark-menu {
        :deep(.el-menu-item),
        :deep(.el-sub-menu__title) {
          span {
            font-size: 14px;
          }
        }
        
        :deep(.el-menu) {
          .el-menu-item {
            span {
              font-size: 13px;
            }
          }
        }
      }
    }
  }
  
  /* 移动端侧边栏调整 */
  .dark-sidebar:not(.mobile-sidebar) {
    display: none !important;
  }
  
  /* 移动端主内容区域全宽 */
  .el-container > .el-container {
    width: 100% !important;
    margin-left: 0 !important;
  }
  
  /* 移动端隐藏折叠状态 */
  .el-aside--collapse {
    width: 0 !important;
  }
}

/* 平板端 (769px - 992px) */
@media (min-width: 769px) and (max-width: 992px) {
  .dark-sidebar:not(.el-aside--collapse) {
    width: 200px !important;
  }
  
  .main-header {
    padding: 0 16px;
  }
  
  .main-content {
    padding: 16px !important;
  }
  
  /* 平板端调整字体大小 */
  .logo-text {
    .logo-main {
      font-size: 13px !important;
    }
    
    .logo-sub {
      font-size: 10px !important;
    }
  }
  
  .menu-item span {
    font-size: 12px !important;
  }
}

/* 桌面端 (993px以上) */
@media (min-width: 993px) {
  .mobile-header {
    display: none !important;
  }
  
  .mobile-overlay {
    display: none !important;
  }
  
  .dark-sidebar.mobile-sidebar {
    position: relative !important;
    left: 0 !important;
    width: v-bind(getSidebarWidth) !important;
  }
}

/* 横屏优化 */
@media (max-height: 600px) and (orientation: landscape) {
  .mobile-header {
    height: 48px;
    padding: 0 12px;
  }
  
  .main-content {
    margin-top: 48px;
    height: calc(100vh - 48px) !important;
  }
  
  .dark-sidebar {
    .sidebar-header {
      padding: 12px 16px;
    }
    
    .menu-wrapper {
      .dark-menu {
        :deep(.el-menu-item),
        :deep(.el-sub-menu__title) {
          height: 40px;
          line-height: 40px;
        }
        
        :deep(.el-menu) {
          .el-menu-item {
            height: 32px;
            line-height: 32px;
          }
        }
      }
    }
  }
}

/* 防止移动端横屏时字体过小 */
@media (max-width: 768px) and (orientation: landscape) {
  html {
    font-size: 16px;
  }
  
  .main-content {
    padding: 12px !important;
  }
}

/* 版权页脚样式 */
.app-footer {
  background: #f8fafc;
  border-top: 1px solid #e2e8f0;
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 -1px 3px rgba(0, 0, 0, 0.05);
}

.footer-content {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
}

.copyright {
  color: #64748b;
  font-size: 12px;
  letter-spacing: 0.5px;
  font-weight: 400;
}

.copyright::before {
  content: '©';
  margin-right: 6px;
  color: #0ea5e9;
}

/* 移动端版权页脚适配 */
@media (max-width: 768px) {
  .app-footer {
    height: 36px !important;
  }
  
  .copyright {
    font-size: 11px;
  }
}

/* 触摸设备优化 */
@media (hover: none) and (pointer: coarse) {
  .menu-item,
  .user-info,
  .mobile-icon {
    min-height: 44px;
    min-width: 44px;
  }
  
  .el-menu-item,
  .el-sub-menu__title {
    &:active {
      background-color: rgba(255, 255, 255, 0.1) !important;
    }
  }
}
</style>