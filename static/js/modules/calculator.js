// ===== 计算引擎模块 =====
export const calculator = {
    // 计算当日总盈亏
    calculateDailyPnl(holdings) {
        return holdings.reduce((total, holding) => {
            const dailyPnl = this.calculateDailyPnlForHolding(holding);
            return total + dailyPnl;
        }, 0);
    },

    // 计算单个持仓的今日盈亏
    calculateDailyPnlForHolding(holding) {
        const quantity = parseInt(holding.quantity || 0);
        const priceChange = parseFloat(holding.price_change || 0);
        
        // 今日盈亏 = 持仓数量 × 价格变动
        return quantity * priceChange;
    },

    // 计算权重
    calculateWeights(holdings, portfolioTotalValue) {
        return holdings.map(holding => {
            const marketValue = parseFloat(holding.market_value || 0);
            return {
                ...holding,
                current_weight: portfolioTotalValue > 0 ? marketValue / portfolioTotalValue : 0
            };
        });
    }
};
