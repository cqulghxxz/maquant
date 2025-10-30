// ===== 主应用逻辑 =====
import CONFIG from './modules/config.js';
import { utils } from './modules/utils.js';
import { api } from './modules/api.js';
import { renderer } from './modules/renderer.js';
import { strategyMonitor } from './modules/strategyMonitor.js';

// ===== 应用主类 =====
class MAQuantApp {
    constructor() {
        this.elements = {};
        this.init();
    }

    // 初始化应用
    init() {
        this.cacheElements();
        this.bindEvents();
        this.setupEventListeners();
        this.initializeApp();
    }

    // 缓存DOM元素
    cacheElements() {
        this.elements = {
            etfTableBody: document.getElementById('etf-table-body'),
            etfCount: document.getElementById('etf-count'),
            stockValue: document.getElementById('stock-value'),        // 新增：持仓市值
            cashBalance: document.getElementById('cash-balance'),      // 新增：现金及货币基金
            updateTime: document.getElementById('update-time'),
            portfolioValue: document.getElementById('portfolio-value'),
            totalPnl: document.getElementById('total-pnl'),
            totalReturn: document.getElementById('total-return'),
            dailyPnl: document.getElementById('daily-pnl'),
            notification: document.getElementById('notification'),
            apiStatus: document.getElementById('api-status'),
            dbStatus: document.getElementById('db-status'),
            priceStatus: document.getElementById('price-status'),
            lastSync: document.getElementById('last-sync'),
            portfolioName: document.getElementById('portfolio-name'),
            investmentHorizon: document.getElementById('investment-horizon'),
            annualInvestment: document.getElementById('annual-investment'),
            initialCapital: document.getElementById('initial-capital'),
            priceMonitor: document.getElementById('price-monitor'),
            weightChart: document.getElementById('weight-chart'),
            // 新增：启动时间和运行时长元素
            startDate: document.getElementById('start-date'),
            runningDuration: document.getElementById('running-duration')
        };

        // 暴露给其他模块使用
        window.appElements = this.elements;
    }

    // 绑定事件 - 添加安全检查
    bindEvents() {
        // 安全的按钮事件绑定
        this.safeBindEvent('update-prices-btn', 'click', () => api.updatePrices());
        this.safeBindEvent('update-prices-action', 'click', () => api.updatePrices());
        this.safeBindEvent('calculate-weights-btn', 'click', () => api.calculateWeights());
        this.safeBindEvent('weight-calc-action', 'click', () => api.calculateWeights());
        this.safeBindEvent('refresh-data-btn', 'click', () => api.loadPortfolioData());
        
        this.safeBindEvent('system-health-btn', 'click', () => {
            api.checkSystemHealth();
            api.checkSystemStatus();
            utils.showNotification('系统状态已检查', 'info');
        });
        
        this.safeBindEvent('portfolio-analysis-btn', 'click', () => {
            utils.showNotification('组合分析功能开发中...', 'info');
        });
    }

    // 安全的事件绑定方法
    safeBindEvent(elementId, eventType, handler) {
        const element = document.getElementById(elementId);
        if (element) {
            element.addEventListener(eventType, handler);
        } else {
            console.warn(`元素 #${elementId} 未找到，无法绑定 ${eventType} 事件`);
        }
    }

    // 设置事件监听器
    setupEventListeners() {
        // 监听投资组合数据加载完成事件
        window.addEventListener('portfolioDataLoaded', (event) => {
            const data = event.detail;
            this.handlePortfolioData(data);
        });
    }

    // 处理投资组合数据
    handlePortfolioData(data) {
        renderer.renderPortfolioTable(data);
        renderer.updateStats(data);
        renderer.renderSimpleWeightChart(data.holdings);
        renderer.updatePriceMonitor(data.holdings);
        
        // 策略监控
        const portfolio = data.portfolio;
        const totalValue = parseFloat(data.summary.total_value || 0);
        strategyMonitor.updateMonitorDisplay(data.holdings, totalValue);
    }

    // 在MAQuantApp类中添加运行时长计算方法
    updateRunningDuration() {
        const startDateElement = this.elements.startDate;
        const runningDurationElement = this.elements.runningDuration;
        
        if (!startDateElement || !runningDurationElement) {
            console.warn('启动时间或运行时长元素未找到');
            return;
        }

        // 获取启动时间
        const startDateStr = startDateElement.textContent || '2025.10.09';
        const startDate = this.parseStartDate(startDateStr);
        
        if (!startDate) {
            console.error('启动时间格式错误:', startDateStr);
            return;
        }

        // 计算运行时长
        const duration = this.calculateRunningDuration(startDate);
        
        // 更新显示
        runningDurationElement.textContent = duration;
    }

    // 解析启动时间
    parseStartDate(dateStr) {
        try {
            const normalizedDateStr = dateStr.replace(/[./]/g, '-');
            const date = new Date(normalizedDateStr);
            
            if (isNaN(date.getTime())) {
                throw new Error('无效的日期');
            }
            
            return date;
        } catch (error) {
            console.error('解析启动时间失败:', error);
            return null;
        }
    }

    // 计算运行时长
    calculateRunningDuration(startDate) {
        const currentDate = new Date();
        
        let years = currentDate.getFullYear() - startDate.getFullYear();
        let months = currentDate.getMonth() - startDate.getMonth();
        let days = currentDate.getDate() - startDate.getDate();

        // 处理天数负数情况
        if (days < 0) {
            months--;
            const lastMonth = new Date(currentDate.getFullYear(), currentDate.getMonth(), 0);
            days += lastMonth.getDate();
        }

        // 处理月份负数情况
        if (months < 0) {
            years--;
            months += 12;
        }

        return `${years}年${months}月${days}天`;
    }

    // 安排每天更新运行时长
    scheduleDailyDurationUpdate() {
        const now = new Date();
        const tomorrow = new Date(now);
        tomorrow.setDate(tomorrow.getDate() + 1);
        tomorrow.setHours(0, 0, 1, 0);
        
        const timeUntilUpdate = tomorrow.getTime() - now.getTime();
        
        setTimeout(() => {
            this.updateRunningDuration();
            setInterval(() => this.updateRunningDuration(), 24 * 60 * 60 * 1000);
        }, timeUntilUpdate);
    }


    // 初始化用户信息
    async initUserInfo() {
        try {
            const response = await fetch('/api/system/status');
            if (response.ok) {
                const systemStatus = await response.json();
                if (systemStatus && systemStatus.user) {
                    this.updateUserDisplay(systemStatus.user);
                }
            }
        } catch (error) {
            console.error('初始化用户信息失败:', error);
        }
    }

    // 更新用户信息显示
    updateUserDisplay(userData) {
        const userNameEl = document.querySelector('.user-info .username');
        const userRoleEl = document.querySelector('.user-info .user-role');
        
        if (userNameEl) {
            userNameEl.textContent = `👤 ${userData.username}`;
        }
        
        if (userRoleEl) {
            // 在数据库修改前，显示：Administrator · admin
            userRoleEl.textContent = `${userData.display_name}`;
        }
        
        console.log('✅ 用户信息已更新:', userData);
    }

    // 初始化应用
    initializeApp() {
        console.log('🚀 MAQuant 应用初始化...');
        // 新增：初始化用户信息
        this.initUserInfo();
        api.loadPortfolioData();
        api.checkSystemHealth();
        api.checkSystemStatus();

        // 定时任务
        setInterval(() => api.loadPortfolioData(), CONFIG.REFRESH_INTERVAL);
        setInterval(() => {
            api.checkSystemHealth();
            api.checkSystemStatus();
        }, CONFIG.HEALTH_CHECK_INTERVAL);

        // 初始化运行时长计算
        try {
            this.updateRunningDuration();
            this.scheduleDailyDurationUpdate();
            console.log('✅ 运行时长计算模块已初始化');
        } catch (error) {
            console.warn('⚠️ 运行时长计算模块初始化失败:', error);
        }

        utils.showNotification('MAQuant 系统已就绪', 'success');
    }
}

// ===== 登出功能 =====
async function logout() {
    try {
        // 显示确认对话框
        const confirmed = confirm('确定要退出登录吗？');
        if (!confirmed) return;

        // 显示加载状态
        if (window.showNotification) {
            window.showNotification('正在退出登录...', 'info');
        }

        const response = await fetch('/api/auth/logout', { method: 'POST' });
        const data = await response.json();
        
        if (data.success) {
            if (window.showNotification) {
                window.showNotification('已成功退出登录', 'success');
            }
            // 延迟跳转，让用户看到成功消息
            setTimeout(() => {
                window.location.href = '/login';
            }, 1500);
        } else {
            if (window.showNotification) {
                window.showNotification('退出登录失败，请重试', 'error');
            }
        }
    } catch (error) {
        console.error('退出登录请求失败:', error);
        if (window.showNotification) {
            window.showNotification('网络错误，请检查连接', 'error');
        }
        // 即使请求失败也跳转到登录页
        setTimeout(() => {
            window.location.href = '/login';
        }, 2000);
    }
}

// 暴露给全局使用
window.logout = logout;

// ===== 应用启动 =====
document.addEventListener('DOMContentLoaded', () => {
    window.maQuantApp = new MAQuantApp();
});
