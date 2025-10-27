import { utils } from './utils.js';
import { calculator } from './calculator.js';

// ===== 渲染函数 =====
export const renderer = {
    // 渲染ETF持仓表格
    renderPortfolioTable(data) {
        const elements = window.appElements;
        elements.etfTableBody.innerHTML = data.holdings.map(holding => {
            const costPrice = parseFloat(holding.avg_cost).toFixed(4);
            const weight = (holding.current_weight * 100).toFixed(2);
            const currentPrice = parseFloat(holding.current_price).toFixed(4);
            const changePercent = parseFloat(holding.change_percent || 0).toFixed(2);
            const changeClass = utils.getColorClass(holding.change_percent);
            const changeSymbol = holding.change_percent >= 0 ? '+' : '';
            
            const pnl = parseFloat(holding.unrealized_pnl || 0);
            const pnlPercent = parseFloat(holding.unrealized_pnl_percent || 0).toFixed(2);
            const pnlClass = utils.getColorClass(pnl);
            // 修改：亏损时显示负号
            const pnlSymbol = pnl >= 0 ? '+' : '-';
            
            // 计算今日盈亏
            const dailyPnl = calculator.calculateDailyPnlForHolding(holding);
            const dailyPnlClass = utils.getColorClass(dailyPnl);
            // 修改：亏损时显示负号
            const dailyPnlSymbol = dailyPnl >= 0 ? '+' : '-';
            const dailyPnlPercent = (dailyPnl / (holding.market_value - dailyPnl) * 100 || 0).toFixed(2);
            
            return `
                <tr>
                    <td><div class="stock-code">${holding.etf_code}</div></td>
                    <td>${holding.etf_name}</td>
                    <td>${holding.asset_class}</td>
                    <td>${parseInt(holding.quantity).toLocaleString()} 股</td>
                    <td>¥${costPrice}</td>
                    <td><strong>¥${currentPrice}</strong></td>
                    <td class="${changeClass}">
                        <strong>${changeSymbol}${changePercent}%</strong>
                        <div style="font-size: 0.8rem; opacity: 0.8;">
                            ${changeSymbol}${parseFloat(holding.price_change || 0).toFixed(3)}
                        </div>
                    </td>
                    <td><strong>${utils.formatCurrency(holding.market_value)}</strong></td>
                    <td>
                        <!-- 总盈亏 -->
                        <div class="${pnlClass}">
                            <strong>${pnlSymbol}${utils.formatCurrency(Math.abs(pnl))}</strong>
                        </div>
                        <div class="pnl-badge ${pnlClass === 'positive' ? 'pnl-positive' : 'pnl-negative'}">
                            ${pnlSymbol}${Math.abs(pnlPercent)}%
                        </div>
                        <!-- 今日盈亏 -->
                        <div style="margin-top: 4px; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 4px;">
                            <div class="${dailyPnlClass}" style="font-size: 0.8rem;">
                                ${dailyPnlSymbol}${utils.formatCurrency(Math.abs(dailyPnl))}
                            </div>
                            <div class="pnl-badge ${dailyPnlClass === 'positive' ? 'pnl-positive' : 'pnl-negative'}" style="font-size: 0.7rem; padding: 1px 4px;">
                                今日 ${dailyPnlSymbol}${Math.abs(dailyPnlPercent)}%
                            </div>
                        </div>
                    </td>
                    <td>
                        <div>${weight}%</div>
                        <div class="weight-bar">
                            <div class="weight-fill" style="width: ${weight}%"></div>
                        </div>
                        <div class="weight-text">目标: ${(holding.target_weight * 100).toFixed(2)}%</div>
                    </td>
                </tr>
            `;
        }).join('');
    },

    // 更新统计信息
    updateStats(data) {
        const elements = window.appElements;
        const portfolio = data.portfolio;
        const summary = data.summary;
        
        const totalValue = parseFloat(data.summary.total_value || 0);
        const totalPnl = parseFloat(summary.total_unrealized_pnl || 0);
        const totalReturn = parseFloat(summary.total_return_percent || 0);
        const dailyPnl = calculator.calculateDailyPnl(data.holdings);
        const stockValue = data.holdings.reduce((sum, holding) => sum + parseFloat(holding.market_value || 0), 0);
        const cashBalance = totalValue - stockValue;

        // 更新数值显示
        elements.etfCount.textContent = summary.total_holdings;
        elements.stockValue.textContent = utils.formatCurrency(stockValue);
        elements.cashBalance.textContent = utils.formatCurrency(cashBalance);
        elements.portfolioValue.textContent = utils.formatCurrency(totalValue);
        
        // 当日盈亏颜色设置 - 修改：亏损时显示负号
        elements.dailyPnl.textContent = `${dailyPnl >= 0 ? '+' : '-'}${utils.formatCurrency(Math.abs(dailyPnl))}`;
        elements.dailyPnl.className = `value ${dailyPnl >= 0 ? 'positive' : 'negative'}`;
        
        // 头部状态值的颜色 - 修改：亏损时显示负号
        elements.totalPnl.textContent = `${totalPnl >= 0 ? '+' : '-'}${utils.formatCurrency(Math.abs(totalPnl))}`;
        elements.totalPnl.className = `status-value ${totalPnl >= 0 ? 'positive' : 'negative'}`;
        
        elements.totalReturn.textContent = `${totalReturn >= 0 ? '+' : '-'}${Math.abs(totalReturn).toFixed(2)}%`;
        elements.totalReturn.className = `status-value ${totalReturn >= 0 ? 'positive' : 'negative'}`;

        // 更新组合信息
        elements.portfolioName.textContent = portfolio.portfolio_name;
        elements.investmentHorizon.textContent = `${portfolio.investment_period}年`;
        elements.annualInvestment.textContent = `¥${parseFloat(portfolio.annual_investment).toLocaleString()}`;
        elements.initialCapital.textContent = `¥${parseFloat(portfolio.initial_capital).toLocaleString()}`;

        // 更新时间
        if (summary.last_updated) {
            elements.updateTime.textContent = utils.formatTimeSimple(summary.last_updated);
        } else {
            elements.updateTime.textContent = utils.getCurrentChineseTime();
        }
    },

    // 渲染权重图表
    renderSimpleWeightChart(holdings) {
        const elements = window.appElements;
        
        // 计算现金比例
        const cashBalance = parseFloat(document.getElementById('cash-balance')?.textContent.replace(/[^0-9.-]+/g, "") || 0);
        const portfolioValue = parseFloat(document.getElementById('portfolio-value')?.textContent.replace(/[^0-9.-]+/g, "") || 0);
        const cashWeight = portfolioValue > 0 ? (cashBalance / portfolioValue * 100) : 0;

        // 对持仓进行排序（排除现金，因为现金单独显示）
        const sortedHoldings = [...holdings].sort((a, b) => b.current_weight - a.current_weight);
        
        let html = sortedHoldings.map(holding => {
            const weight = (holding.current_weight * 100).toFixed(2);
            const targetWeight = (holding.target_weight * 100).toFixed(2);
            const toleranceLower = (holding.tolerance_lower * 100).toFixed(0);
            const toleranceUpper = (holding.tolerance_upper * 100).toFixed(0);
            
            return `
                <div class="weight-item">
                    <div class="weight-header">
                        <span class="weight-label">${holding.etf_code}</span>
                        <span class="weight-percent">${weight}%</span>
                    </div>
                    <div class="weight-bar">
                        <div class="weight-fill" style="width: ${weight}%"></div>
                    </div>
                    <div class="weight-text">
                        ${holding.etf_name} 【目标: ${targetWeight}%，容忍范围：${toleranceLower}%-${toleranceUpper}%】
                    </div>
                </div>
            `;
        }).join('');

        // 添加现金行
        html += `
            <div class="weight-item">
                <div class="weight-header">
                    <span class="weight-label">CASH & MF</span>
                    <span class="weight-percent">${cashWeight.toFixed(2)}%</span>
                </div>
                <div class="weight-bar">
                    <div class="weight-fill" style="width: ${cashWeight}%"></div>
                </div>
                <div class="weight-text">
                    现金及货币基金 【目标: 0%，容忍范围：0%-2%】
                </div>
            </div>
        `;

        elements.weightChart.innerHTML = html;
    },

    // 更新价格监控面板
    updatePriceMonitor(holdings) {
        const elements = window.appElements;
        const priceItems = holdings.filter(holding => holding.current_price && holding.change_percent);
        
        if (priceItems.length === 0) {
            elements.priceMonitor.innerHTML = '<div style="text-align: center; color: #aaa; padding: 20px;">暂无价格数据，请点击"更新价格"</div>';
            return;
        }

    // 简化方案：直接用持仓市值和今日盈亏计算真实涨跌幅
    const stockValue = holdings.reduce((sum, holding) => sum + parseFloat(holding.market_value || 0), 0);
    const dailyPnl = calculator.calculateDailyPnl(holdings);
    
    let avgChange = 0;
    if (stockValue - dailyPnl > 0) {  // 避免除零
        avgChange = (dailyPnl / (stockValue - dailyPnl)) * 100;
    }
        const avgChangeClass = utils.getColorClass(avgChange);
        // 修改：平均涨跌幅也显示负号
        const avgChangeSymbol = avgChange >= 0 ? '+' : '-';

        const monitorHTML = priceItems.map(holding => {
            const changeClass = utils.getColorClass(holding.change_percent);
            const changeSymbol = holding.change_percent >= 0 ? '+' : '';
            
            return `
                <div class="price-item">
                    <div class="price-info">
                        <div class="price-code">${holding.etf_code}</div>
                        <div>¥${parseFloat(holding.current_price).toFixed(4)}</div>
                    </div>
                    <div class="price-change ${changeClass}">
                        ${changeSymbol}${parseFloat(holding.change_percent).toFixed(2)}%
                    </div>
                </div>
            `;
        }).join('');

        elements.priceMonitor.innerHTML = `
            <div style="text-align: center; margin-bottom: 15px; padding: 10px; background: rgba(255,255,255,0.05); border-radius: 8px;">
                <div style="font-size: 1.2rem; color: ${avgChange >= 0 ? '#fa5252' : '#40c057'};">
                    ${avgChangeSymbol}${Math.abs(avgChange).toFixed(2)}%
                </div>
                <div style="font-size: 0.8rem; opacity: 0.7;">平均涨跌幅</div>
            </div>
            ${monitorHTML}
        `;
    }
};
