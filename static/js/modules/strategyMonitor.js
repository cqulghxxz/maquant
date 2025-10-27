import { utils } from './utils.js';

// ===== 策略监控功能 =====
export const strategyMonitor = {
    // 策略配置 - 来自投资手册
    targetWeights: {
        '510330.XSHG': 0.30, '159915.XSHE': 0.20, '510500.XSHG': 0.15,
        '513100.XSHG': 0.15, '159920.XSHE': 0.10, '511260.XSHG': 0.10
    },
    
    toleranceRanges: {
        '510330.XSHG': { min: 0.25, max: 0.35 },
        '159915.XSHE': { min: 0.14, max: 0.26 },
        '510500.XSHG': { min: 0.10, max: 0.20 },
        '513100.XSHG': { min: 0.09, max: 0.21 },
        '159920.XSHE': { min: 0.05, max: 0.15 },
        '511260.XSHG': { min: 0.07, max: 0.13 }
    },

    // 检查权重偏离
    checkWeightDeviations(holdings) {
        const deviations = [];
        let needsRebalance = false;

        holdings.forEach(holding => {
            const etfCode = holding.etf_code;
            const currentWeight = holding.current_weight;
            const targetWeight = this.targetWeights[etfCode];
            const tolerance = this.toleranceRanges[etfCode];
            
            if (!tolerance) return;

            let status = 'compliant';
            let message = '';
            
            if (currentWeight < tolerance.min) {
                status = 'warning';
                message = `权重${(currentWeight*100).toFixed(1)}%低于下限${(tolerance.min*100).toFixed(1)}%`;
                needsRebalance = true;
            } else if (currentWeight > tolerance.max) {
                status = 'danger';
                message = `权重${(currentWeight*100).toFixed(1)}%超过上限${(tolerance.max*100).toFixed(1)}%`;
                needsRebalance = true;
            }

            if (message) {
                deviations.push({
                    etfCode,
                    etfName: holding.etf_name,
                    currentWeight: currentWeight * 100,
                    targetWeight: targetWeight * 100,
                    tolerance: `${(tolerance.min*100).toFixed(1)}%-${(tolerance.max*100).toFixed(1)}%`,
                    status,
                    message
                });
            }
        });

        return { deviations, needsRebalance };
    },

    // 更新监控显示
    updateMonitorDisplay(holdings) {
        const { deviations, needsRebalance } = this.checkWeightDeviations(holdings);
        this.renderStrategyStatus(deviations);
        
        if (deviations.length > 0) {
            utils.showNotification(`检测到 ${deviations.length} 个权重偏离`, 'warning');
        }
        
        return { deviations, needsRebalance };
    },

    // 渲染策略状态
    renderStrategyStatus(deviations) {
        const warningCount = deviations.filter(d => d.status === 'warning').length;
        const dangerCount = deviations.filter(d => d.status === 'danger').length;
        
        // 创建或更新策略监控面板
        let monitorPanel = document.getElementById('strategy-monitor-panel');
        if (!monitorPanel) {
            monitorPanel = document.createElement('div');
            monitorPanel.id = 'strategy-monitor-panel';
            monitorPanel.className = 'card';
            monitorPanel.style.marginBottom = '20px';
            monitorPanel.style.background = 'rgba(255,255,255,0.02)';
            
            // 插入到ETF持仓表格之前
            const etfTableCard = document.querySelector('.left-panel .card');
            etfTableCard.parentNode.insertBefore(monitorPanel, etfTableCard);
        }
        
        monitorPanel.innerHTML = `
            <div class="card-header">
                <div class="card-title">🎯 策略合规监控</div>
                <div class="card-actions">
                    <button class="btn btn-secondary" id="check-strategy-btn">
                        <i class="fas fa-shield-alt"></i> 检查策略
                    </button>
                </div>
            </div>
            <div class="strategy-status">
                <div style="display: flex; gap: 20px; justify-content: center; margin-bottom: ${deviations.length > 0 ? '15px' : '0'};">
                    <div style="display: flex; align-items: center; gap: 8px; color: ${deviations.length === 0 ? '#40c057' : '#fab005'}">
                        <i class="fas ${deviations.length === 0 ? 'fa-check-circle' : 'fa-exclamation-triangle'}"></i>
                        <span>${deviations.length === 0 ? '策略合规' : '需调整'}</span>
                    </div>
                    <div style="display: flex; align-items: center; gap: 8px; color: ${warningCount > 0 ? '#fab005' : '#adb5bd'}">
                        <i class="fas fa-exclamation-triangle"></i>
                        <span>${warningCount} 个预警</span>
                    </div>
                    <div style="display: flex; align-items: center; gap: 8px; color: ${dangerCount > 0 ? '#fa5252' : '#adb5bd'}">
                        <i class="fas fa-times-circle"></i>
                        <span>${dangerCount} 个违规</span>
                    </div>
                </div>
                ${deviations.length > 0 ? `
                <div style="margin-top: 15px;">
                    ${deviations.map(deviation => `
                        <div style="padding: 12px; margin: 8px 0; background: rgba(255,255,255,0.05); border-radius: 8px; border-left: 4px solid ${deviation.status === 'danger' ? '#fa5252' : '#fab005'}">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div>
                                    <strong>${deviation.etfCode}</strong> - ${deviation.etfName}
                                </div>
                                <div style="color: ${deviation.status === 'danger' ? '#fa5252' : '#fab005'}">
                                    ${deviation.message}
                                </div>
                            </div>
                            <div style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">
                                当前: ${deviation.currentWeight.toFixed(1)}% | 目标: ${deviation.targetWeight.toFixed(1)}% | 容忍: ${deviation.tolerance}
                            </div>
                        </div>
                    `).join('')}
                </div>
                ` : ''}
            </div>
        `;

        // 绑定检查策略按钮事件
        document.getElementById('check-strategy-btn').addEventListener('click', () => {
            this.updateMonitorDisplay(holdings);
            utils.showNotification('策略检查完成', 'info');
        });
    }
};
