import CONFIG from './config.js';
import { utils } from './utils.js';

// ===== API调用函数 =====
export const api = {
    // 加载投资组合数据
    async loadPortfolioData() {
        try {
            utils.showNotification('正在加载投资组合数据...', 'info');
            
            const response = await fetch(`${CONFIG.API_BASE}/portfolios/1`);
            if (!response.ok) throw new Error('获取投资组合数据失败');
            
            const data = await response.json();
            
            // 触发渲染事件
            window.dispatchEvent(new CustomEvent('portfolioDataLoaded', { detail: data }));
            
            utils.showNotification('投资组合数据加载成功', 'success');
            utils.updateLastSync();
            
        } catch (error) {
            console.error('Error loading portfolio:', error);
            utils.showNotification('加载投资组合数据失败: ' + error.message, 'error');
        }
    },

    // 更新价格
    async updatePrices() {
        try {
            utils.showNotification('正在更新实时价格...', 'info');
            
            const response = await fetch(`${CONFIG.API_BASE}/portfolios/prices/update-realtime`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            });
            
            if (!response.ok) throw new Error('价格更新失败');
            
            const result = await response.json();
            if (result.success) {
                utils.showNotification('价格更新完成', 'success');
                setTimeout(() => this.loadPortfolioData(), 1000);
            } else {
                throw new Error(result.error || '价格更新失败');
            }
            
        } catch (error) {
            console.error('Error updating prices:', error);
            utils.showNotification('价格更新失败: ' + error.message, 'error');
        }
    },

    // 计算权重
    async calculateWeights() {
        try {
            utils.showNotification('正在计算权重...', 'info');
            
            const response = await fetch(`${CONFIG.API_BASE}/portfolios/calculate-weights`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({})
            });
            
            if (!response.ok) throw new Error('权重计算失败');
            
            const result = await response.json();
            if (result.success) {
                utils.showNotification('权重计算完成', 'success');
                setTimeout(() => this.loadPortfolioData(), 1000);
            } else {
                throw new Error(result.error || '权重计算失败');
            }
            
        } catch (error) {
            console.error('Error calculating weights:', error);
            utils.showNotification('权重计算失败: ' + error.message, 'error');
        }
    },

    // 检查系统健康状态
    async checkSystemHealth() {
        try {
            const response = await fetch(`${CONFIG.API_BASE}/health`);
            const elements = window.appElements;
            
            if (response.ok) {
                elements.apiStatus.textContent = '正常';
                elements.dbStatus.textContent = '连接正常';
            } else {
                throw new Error('API响应异常');
            }
        } catch (error) {
            const elements = window.appElements;
            elements.apiStatus.textContent = '异常';
            elements.dbStatus.textContent = '连接失败';
        }
    },

    // 检查系统状态
    async checkSystemStatus() {
        try {
            const response = await fetch(`${CONFIG.API_BASE}/system/status`);
            const elements = window.appElements;
            
            if (response.ok) {
                const status = await response.json();
                elements.priceStatus.textContent = status.price_update;
            }
        } catch (error) {
            const elements = window.appElements;
            elements.priceStatus.textContent = '未知';
        }
    }
};
