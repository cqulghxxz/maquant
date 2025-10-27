// ===== 工具函数 =====
export const utils = {
    // 显示通知
    showNotification(message, type = 'success') {
        const notification = document.getElementById('notification');
        if (!notification) return;
        
        notification.textContent = message;
        notification.className = `notification ${type}`;
        notification.style.display = 'block';
        
        setTimeout(() => {
            notification.style.display = 'none';
        }, 3000);
    },

    // 更新最后同步时间
    updateLastSync() {
        const lastSyncElement = document.getElementById('last-sync');
        if (!lastSyncElement) return;
        
        lastSyncElement.textContent = this.getCurrentChineseTime();
    },

    // 格式化货币显示
    formatCurrency(value, decimals = 2) {
        const numValue = parseFloat(value) || 0;
        return `¥${Math.abs(numValue).toLocaleString(undefined, {
            minimumFractionDigits: decimals,
            maximumFractionDigits: decimals
        })}`;
    },

    // 获取颜色类名
    getColorClass(value) {
        const numValue = parseFloat(value) || 0;
        return numValue >= 0 ? 'positive' : 'negative';
    },

    // 格式化国内时间（修复版）
    formatChineseTime(dateString) {
        try {
            if (!dateString) return this.getCurrentChineseTime();
            
            const date = new Date(dateString);
            return date.toLocaleTimeString('zh-CN', {
                timeZone: 'Asia/Shanghai',
                hour12: false,
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
        } catch (error) {
            console.error('formatChineseTime 错误:', error);
            return this.getCurrentChineseTime();
        }
    },

    // 获取当前国内时间（修复版）
    getCurrentChineseTime() {
        try {
            return new Date().toLocaleTimeString('zh-CN', {
                timeZone: 'Asia/Shanghai',
                hour12: false,
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
        } catch (error) {
            console.error('getCurrentChineseTime 错误:', error);
            // 降级方案
            const now = new Date();
            const hours = now.getHours().toString().padStart(2, '0');
            const minutes = now.getMinutes().toString().padStart(2, '0');
            const seconds = now.getSeconds().toString().padStart(2, '0');
            return `${hours}:${minutes}:${seconds}`;
        }
    },

    // 简单的时间格式化（修复版）
    formatTimeSimple(dateString) {
        try {
            if (!dateString) return '--:--:--';
            
            const date = new Date(dateString);
            return date.toLocaleTimeString('zh-CN', {
                timeZone: 'Asia/Shanghai',
                hour12: false,
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
        } catch (error) {
            console.error('时间格式转换错误:', error, '原始时间:', dateString);
            
            // 降级方案
            try {
                const date = new Date(dateString);
                const hours = date.getHours().toString().padStart(2, '0');
                const minutes = date.getMinutes().toString().padStart(2, '0');
                const seconds = date.getSeconds().toString().padStart(2, '0');
                return `${hours}:${minutes}:${seconds}`;
            } catch (fallbackError) {
                return '--:--:--';
            }
        }
    },

    // 新增：完整的日期时间格式化
    formatDateTime(dateString) {
        try {
            if (!dateString) return '--';
            
            const date = new Date(dateString);
            return date.toLocaleString('zh-CN', {
                timeZone: 'Asia/Shanghai',
                year: 'numeric',
                month: '2-digit',
                day: '2-digit',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit',
                hour12: false
            }).replace(/\//g, '-');
        } catch (error) {
            console.error('formatDateTime 错误:', error);
            return '--';
        }
    },

    // 数字格式化
    formatNumber(value, decimals = 2) {
        const numValue = parseFloat(value) || 0;
        return Math.abs(numValue).toLocaleString(undefined, {
            minimumFractionDigits: decimals,
            maximumFractionDigits: decimals
        });
    }
};