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
            background-color="transparent"
            text-color="rgba(255, 255, 255, 0.85)"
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
            <div class="system-status">
              <div class="status-item">
                <div class="status-dot active"></div>
                <span class="status-text">系统运行中</span>
              </div>
              <div class="runtime-info">
                <div class="runtime-item">
                  <span class="runtime-label">运行时间</span>
                  <span class="runtime-value">{{ systemRuntime }}</span>
                </div>
              </div>
            </div>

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
              <div class="breadcrumb-title">{{ pageTitle }}</div>
              <div class="breadcrumb-sub">实时监控 · 数据驱动</div>
            </div>
            <div class="header-right">
              <div class="header-time">
                <span class="time-label">今日</span>
                <span class="time-value">{{ currentDate }}</span>
              </div>
              <div class="user-info">
                <div class="user-avatar">
                  <div class="avatar-inner">A</div>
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
          <router-view v-slot="{ Component }">
            <transition name="page-fade" mode="out-in">
              <component :is="Component" />
            </transition>
          </router-view>
        </el-main>

        <!-- 版权页脚 -->
        <el-footer class="app-footer" height="40px">
          <div class="footer-content">
            <span class="copyright">© 2025 MAQuant 量化投资系统 · 宪法驱动 · 数据即决策</span>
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
  initialAmount: 300000,
  quarterlyInvestment: 7500,
  startDate: '2025.10.09',
})

// 今日日期
const currentDate = computed(() => {
  const now = new Date()
  const weekdays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']
  return `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日 ${weekdays[now.getDay()]}`
})

// 计算侧边栏宽度
const getSidebarWidth = computed(() => {
  if (isMobile.value) {
    return '280px'
  }
  return isCollapsed.value ? '72px' : '256px'
})

// 计算移动端遮罩显示
const showMobileOverlay = computed(() => {
  return isMobile.value && showMobileSidebar.value
})

// 监听窗口大小变化
const handleResize = () => {
  windowWidth.value = window.innerWidth
  isMobile.value = windowWidth.value <= 768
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

// 计算系统运行时间
const systemRuntime = computed(() => {
  const startDate = new Date('2025-10-09')
  const now = new Date()
  let years = now.getFullYear() - startDate.getFullYear()
  let months = now.getMonth() - startDate.getMonth()
  let days = now.getDate() - startDate.getDate()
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

const toggleMobileSidebar = () => {
  showMobileSidebar.value = !showMobileSidebar.value
}

const closeMobileSidebar = () => {
  showMobileSidebar.value = false
}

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
  if (isMobile.value) {
    showMobileSidebar.value = false
  }
}

const handleUserCommand = (command: string) => {
  switch (command) {
    case 'profile': console.log('打开个人资料'); break
    case 'settings': console.log('打开系统设置'); break
    case 'logout': console.log('用户登出'); break
  }
  showUserMenu.value = false
}

const formatCurrency = (value: number) => {
  return `¥${(value / 10000).toFixed(2)}万`
}

const showNotifications = () => {
  console.log('显示通知面板')
}

onMounted(() => {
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

/* ---------- 移动端遮罩 ---------- */
.mobile-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(15, 23, 42, 0.55);
  backdrop-filter: blur(4px);
  z-index: 999;
  animation: fadeIn 0.3s ease;
}

/* ---------- 移动端顶部栏 ---------- */
.mobile-header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 60px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border-light);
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
      gap: 10px;
      cursor: pointer;

      .mobile-logo-icon {
        width: 36px;
        height: 36px;
        background: var(--color-primary-gradient);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 700;
        font-size: 16px;
        box-shadow: var(--shadow-glow-primary);
      }

      .mobile-logo-text {
        font-size: 16px;
        font-weight: 700;
        color: var(--color-text-primary);
      }
    }
  }

  .mobile-header-right {
    display: flex;
    align-items: center;
    gap: 16px;

    .mobile-icon {
      font-size: 20px;
      color: var(--color-text-secondary);
      cursor: pointer;
      padding: 8px;
      border-radius: 10px;
      transition: all 0.2s ease;

      &:hover {
        color: var(--color-primary);
        background: var(--color-primary-soft);
      }
    }

    .mobile-badge {
      :deep(.el-badge__content) {
        background: var(--color-danger);
        transform: scale(0.8);
        transform-origin: top right;
      }
    }
  }
}

/* ---------- 移动端用户菜单 ---------- */
.mobile-user-menu {
  position: absolute;
  top: 100%;
  right: 16px;
  background: var(--color-bg-card);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  min-width: 180px;
  z-index: 1001;
  overflow: hidden;
  animation: slideDown 0.3s ease;
  border: 1px solid var(--color-border-light);

  .user-menu-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 16px;
    cursor: pointer;
    transition: background-color 0.2s ease;
    font-size: 14px;
    color: var(--color-text-primary);

    &:hover { background-color: var(--color-primary-soft); color: var(--color-primary); }

    .el-icon {
      font-size: 16px;
      color: var(--color-text-tertiary);
    }

    &.logout {
      color: var(--color-danger);
      .el-icon { color: var(--color-danger); }
    }
  }

  .user-menu-divider {
    height: 1px;
    background: var(--color-border-light);
    margin: 4px 0;
  }
}

/* ---------- 深色侧边栏 ---------- */
.dark-sidebar {
  background: var(--sidebar-bg);
  border-right: 1px solid var(--sidebar-border);
  box-shadow: var(--shadow-lg);
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  z-index: 1000;

  /* 侧边栏装饰光晕 */
  &::before {
    content: '';
    position: absolute;
    top: -100px;
    right: -100px;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(139, 92, 246, 0.18) 0%, transparent 70%);
    pointer-events: none;
  }

  &::after {
    content: '';
    position: absolute;
    bottom: 20%;
    left: -80px;
    width: 240px;
    height: 240px;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.12) 0%, transparent 70%);
    pointer-events: none;
  }

  &.mobile-sidebar {
    position: fixed;
    left: -280px;
    top: 0;
    bottom: 0;
    width: 280px;
    transition: left 0.3s ease;
    z-index: 1000;

    &.mobile-sidebar-open { left: 0; }

    .menu-wrapper { padding-top: 0; }
  }

  /* ---------- 侧边栏头部 ---------- */
  .sidebar-header {
    padding: 20px 18px;
    border-bottom: 1px solid var(--sidebar-border);
    cursor: pointer;
    transition: background-color 0.3s ease;
    flex-shrink: 0;
    position: relative;
    z-index: 1;

    &:hover { background-color: rgba(255, 255, 255, 0.03); }

    .logo-container {
      display: flex;
      align-items: center;
      justify-content: space-between;
      min-height: 44px;

      .logo {
        display: flex;
        align-items: center;
        gap: 12px;

        .logo-icon-wrapper {
          position: relative;
          width: 40px;
          height: 40px;
          flex-shrink: 0;

          .logo-icon {
            width: 100%;
            height: 100%;
            background: var(--color-primary-gradient);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 800;
            font-size: 18px;
            position: relative;
            z-index: 1;
            box-shadow: var(--shadow-glow-primary);
          }

          .logo-glow {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 48px;
            height: 48px;
            background: var(--color-primary-gradient);
            border-radius: 12px;
            filter: blur(12px);
            opacity: 0.4;
            animation: pulseSoft 2s infinite;
          }
        }

        .logo-text {
          display: flex;
          flex-direction: column;
          gap: 2px;
          overflow: hidden;

          .logo-main {
            font-size: 16px;
            font-weight: 700;
            color: white;
            letter-spacing: -0.02em;
          }

          .logo-sub {
            font-size: 11px;
            color: var(--sidebar-text-muted);
            letter-spacing: 0.02em;
          }
        }
      }

      .collapse-btn {
        color: var(--sidebar-text-muted);
        font-size: 16px;
        cursor: pointer;
        transition: all 0.3s ease;
        flex-shrink: 0;
        padding: 4px;
        border-radius: 6px;

        &:hover {
          color: white;
          background: rgba(255, 255, 255, 0.08);
        }

        &.is-collapsed { transform: rotate(180deg); }
      }
    }
  }

  /* ---------- 菜单包装器 ---------- */
  .menu-wrapper {
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 12px 12px 20px;
    position: relative;
    z-index: 1;

    .dark-menu {
      border: none;
      padding: 0;
      width: 100%;

      :deep(.el-menu-item),
      :deep(.el-sub-menu__title) {
        height: 46px;
        line-height: 46px;
        padding: 0 10px !important;
        transition: all 0.25s ease;
        margin: 3px 0;
        border-radius: 10px;

        &:hover {
          background-color: rgba(255, 255, 255, 0.06) !important;
          color: white !important;

          .menu-item .menu-icon-wrapper {
            background: rgba(99, 102, 241, 0.35);
          }
        }

        &.is-active {
          background: linear-gradient(135deg, rgba(99, 102, 241, 0.35) 0%, rgba(139, 92, 246, 0.25) 100%) !important;
          position: relative;
          box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2);

          &::before {
            content: '';
            position: absolute;
            left: -12px;
            top: 50%;
            transform: translateY(-50%);
            width: 3px;
            height: 20px;
            background: var(--color-primary-gradient);
            border-radius: 0 3px 3px 0;
          }

          .menu-item .menu-icon-wrapper {
            background: var(--color-primary-gradient);
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.35);
          }
        }

        .menu-item {
          display: flex;
          align-items: center;
          gap: 12px;
          height: 100%;
          width: 100%;
          position: relative;

          .menu-icon-wrapper {
            width: 34px;
            height: 34px;
            border-radius: 9px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255, 255, 255, 0.06);
            flex-shrink: 0;
            transition: all 0.25s ease;

            .el-icon {
              font-size: 16px;
              color: rgba(255, 255, 255, 0.85);
              transition: color 0.25s ease;
            }
          }

          span {
            font-size: 13.5px;
            font-weight: 500;
            color: rgba(255, 255, 255, 0.75);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            flex: 1;
          }

          .menu-indicator {
            width: 6px;
            height: 6px;
            background: var(--color-primary-light);
            border-radius: 50%;
            box-shadow: 0 0 8px rgba(129, 140, 248, 0.9);
          }

          .menu-badge {
            min-width: 18px;
            height: 18px;
            padding: 0 5px;
            background: var(--color-danger);
            color: white;
            font-size: 10px;
            font-weight: 700;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-left: auto;

            &.warning { background: var(--color-warning); }
          }
        }
      }

      :deep(.el-menu) {
        background-color: transparent !important;

        .el-menu-item {
          padding-left: 44px !important;
          height: 40px;
          line-height: 40px;
          background-color: transparent !important;

          &:hover { background-color: rgba(255, 255, 255, 0.06) !important; }

          &.is-active {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.3) 0%, rgba(139, 92, 246, 0.2) 100%) !important;

            .submenu-item .submenu-dot {
              background: var(--color-primary-gradient);
              box-shadow: 0 0 8px rgba(129, 140, 248, 0.8);
            }

            .submenu-item span {
              color: white;
              font-weight: 600;
            }
          }

          .submenu-item {
            display: flex;
            align-items: center;
            gap: 10px;

            .submenu-dot {
              width: 6px;
              height: 6px;
              background-color: rgba(255, 255, 255, 0.4);
              border-radius: 50%;
              flex-shrink: 0;
              transition: all 0.25s ease;
            }

            span {
              font-size: 12.5px;
              color: rgba(255, 255, 255, 0.65);
              transition: all 0.25s ease;
              flex: 1;
            }

            .submenu-badge {
              min-width: 16px;
              height: 16px;
              padding: 0 4px;
              background: var(--color-danger);
              color: white;
              font-size: 9px;
              font-weight: 600;
              border-radius: 8px;
              display: flex;
              align-items: center;
              justify-content: center;

              &.warning { background: var(--color-warning); }
            }
          }
        }
      }
    }
  }

  /* ---------- 固定在底部的系统信息 ---------- */
  .fixed-system-info {
    border-top: 1px solid var(--sidebar-border);
    background: rgba(0, 0, 0, 0.15);
    flex-shrink: 0;
    position: relative;
    z-index: 1;

    .system-info {
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;

      .system-status {
        display: flex;
        flex-direction: column;
        gap: 8px;

        .status-item {
          display: flex;
          align-items: center;
          gap: 8px;

          .status-dot {
            width: 6px;
            height: 6px;
            background: var(--color-success);
            border-radius: 50%;
            box-shadow: 0 0 8px var(--color-success);

            &.active { animation: pulseSoft 2s infinite; }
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
            padding: 6px 10px;
            background: rgba(99, 102, 241, 0.1);
            border-radius: 8px;

            .runtime-label {
              font-size: 11px;
              color: var(--sidebar-text-muted);
            }

            .runtime-value {
              font-size: 12px;
              color: var(--color-primary-light);
              font-weight: 600;
            }
          }
        }
      }

      .system-basics {
        display: flex;
        flex-direction: column;
        gap: 8px;

        .basic-item {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: 6px 0;

          .basic-label {
            font-size: 11px;
            color: var(--sidebar-text-muted);
            white-space: nowrap;
          }

          .basic-value {
            font-size: 12px;
            color: rgba(255, 255, 255, 0.9);
            font-weight: 600;
            text-align: right;
            white-space: nowrap;

            &.date {
              color: var(--color-primary-light);
              font-size: 11px;
            }
          }
        }
      }
    }
  }
}

/* ---------- 顶部 Header ---------- */
.main-header {
  height: 72px;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border-light);
  padding: 0 28px;
  display: flex;
  align-items: center;
  position: relative;
  z-index: 10;

  .header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;

    .breadcrumb {
      .breadcrumb-title {
        font-size: 18px;
        font-weight: 700;
        color: var(--color-text-primary);
        letter-spacing: -0.02em;
      }

      .breadcrumb-sub {
        font-size: 12px;
        color: var(--color-text-tertiary);
        margin-top: 2px;
      }
    }

    .header-right {
      display: flex;
      align-items: center;
      gap: 24px;

      .header-time {
        display: flex;
        flex-direction: column;
        align-items: flex-end;

        .time-label {
          font-size: 11px;
          color: var(--color-text-tertiary);
        }

        .time-value {
          font-size: 13px;
          color: var(--color-text-secondary);
          font-weight: 500;
          margin-top: 1px;
        }
      }

      .user-info {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 6px 12px 6px 6px;
        border-radius: 14px;
        background: var(--color-bg);
        transition: all 0.2s ease;
        cursor: pointer;

        &:hover {
          background: var(--color-primary-soft);
          box-shadow: var(--shadow-sm);
        }

        .user-avatar {
          .avatar-inner {
            width: 34px;
            height: 34px;
            background: var(--color-primary-gradient);
            border-radius: 10px;
            color: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 15px;
            box-shadow: var(--shadow-glow-primary);
          }
        }

        .user-detail {
          display: flex;
          flex-direction: column;
          gap: 1px;

          .user-name {
            font-size: 13px;
            font-weight: 600;
            color: var(--color-text-primary);
            white-space: nowrap;
          }

          .user-role {
            font-size: 10.5px;
            color: var(--color-text-tertiary);
            white-space: nowrap;
          }
        }

        .more-btn {
          color: var(--color-text-tertiary);
          font-size: 14px;
          cursor: pointer;
          transition: color 0.2s ease;

          &:hover { color: var(--color-primary); }
        }
      }
    }
  }
}

/* ---------- 主内容区 ---------- */
.main-content {
  padding: 28px;
  background:
    radial-gradient(ellipse 800px 600px at 80% -10%, rgba(139, 92, 246, 0.08), transparent),
    radial-gradient(ellipse 600px 500px at -10% 30%, rgba(99, 102, 241, 0.06), transparent),
    radial-gradient(ellipse 500px 400px at 100% 80%, rgba(16, 185, 129, 0.04), transparent),
    var(--color-bg);
  overflow-y: auto;
  position: relative;
}

/* 页面切换动画 */
.page-fade-enter-active,
.page-fade-leave-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}

.page-fade-enter-from {
  opacity: 0;
  transform: translateY(8px);
}

.page-fade-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}

/* ---------- 动画 ---------- */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideDown {
  from { opacity: 0; transform: translateY(-10px); }
  to { opacity: 1; transform: translateY(0); }
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* ---------- 侧边栏滚动条 ---------- */
.menu-wrapper::-webkit-scrollbar {
  width: 4px;
}

.menu-wrapper::-webkit-scrollbar-track {
  background: transparent;
}

.menu-wrapper::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 2px;
}

.menu-wrapper::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.2);
}

/* ---------- 版权页脚 ---------- */
.app-footer {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(8px);
  border-top: 1px solid var(--color-border-light);
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.footer-content {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
}

.copyright {
  color: var(--color-text-tertiary);
  font-size: 11.5px;
  letter-spacing: 0.02em;
  font-weight: 400;
}

/* ---------- 响应式 ---------- */
@media (max-width: 768px) {
  .mobile-header { display: block !important; }
  .main-header { display: none !important; }
  .main-content { margin-top: 0; padding: 16px !important; }
}
</style>
