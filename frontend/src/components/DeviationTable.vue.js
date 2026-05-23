const __VLS_props = defineProps();
const __VLS_emit = defineEmits(['rebalance']);
const getDeviationClass = (deviation) => {
    const absDeviation = Math.abs(deviation);
    if (absDeviation > 0.05)
        return 'deviation-high';
    if (absDeviation > 0.02)
        return 'deviation-medium';
    return 'deviation-low';
};
const getRiskType = (deviation) => {
    const absDeviation = Math.abs(deviation);
    if (absDeviation > 0.05)
        return 'danger';
    if (absDeviation > 0.02)
        return 'warning';
    return 'success';
};
const getRiskStatus = (deviation) => {
    const absDeviation = Math.abs(deviation);
    if (absDeviation > 0.05)
        return '高风险';
    if (absDeviation > 0.02)
        return '中风险';
    return '低风险';
};
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
// CSS variable injection 
// CSS variable injection end 
const __VLS_0 = {}.ElTable;
/** @type {[typeof __VLS_components.ElTable, typeof __VLS_components.elTable, typeof __VLS_components.ElTable, typeof __VLS_components.elTable, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    data: (__VLS_ctx.data),
    ...{ style: {} },
}));
const __VLS_2 = __VLS_1({
    data: (__VLS_ctx.data),
    ...{ style: {} },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
var __VLS_4 = {};
__VLS_3.slots.default;
const __VLS_5 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_6 = __VLS_asFunctionalComponent(__VLS_5, new __VLS_5({
    prop: "etfCode",
    label: "ETF代码",
    width: "120",
}));
const __VLS_7 = __VLS_6({
    prop: "etfCode",
    label: "ETF代码",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_6));
const __VLS_9 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_10 = __VLS_asFunctionalComponent(__VLS_9, new __VLS_9({
    prop: "etfName",
    label: "资产名称",
}));
const __VLS_11 = __VLS_10({
    prop: "etfName",
    label: "资产名称",
}, ...__VLS_functionalComponentArgsRest(__VLS_10));
const __VLS_13 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_14 = __VLS_asFunctionalComponent(__VLS_13, new __VLS_13({
    label: "当前权重",
    width: "120",
}));
const __VLS_15 = __VLS_14({
    label: "当前权重",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_14));
__VLS_16.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_16.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    ((row.currentWeight * 100).toFixed(1));
}
var __VLS_16;
const __VLS_17 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_18 = __VLS_asFunctionalComponent(__VLS_17, new __VLS_17({
    label: "目标权重",
    width: "120",
}));
const __VLS_19 = __VLS_18({
    label: "目标权重",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_18));
__VLS_20.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_20.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    ((row.targetWeight * 100).toFixed(1));
}
var __VLS_20;
const __VLS_21 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_22 = __VLS_asFunctionalComponent(__VLS_21, new __VLS_21({
    label: "偏离幅度",
    width: "120",
}));
const __VLS_23 = __VLS_22({
    label: "偏离幅度",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_22));
__VLS_24.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_24.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ class: (__VLS_ctx.getDeviationClass(row.deviation)) },
    });
    ((row.deviation * 100).toFixed(1));
}
var __VLS_24;
const __VLS_25 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_26 = __VLS_asFunctionalComponent(__VLS_25, new __VLS_25({
    label: "容忍区间",
    width: "150",
}));
const __VLS_27 = __VLS_26({
    label: "容忍区间",
    width: "150",
}, ...__VLS_functionalComponentArgsRest(__VLS_26));
__VLS_28.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_28.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    ((row.minWeight * 100).toFixed(1));
    ((row.maxWeight * 100).toFixed(1));
}
var __VLS_28;
const __VLS_29 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_30 = __VLS_asFunctionalComponent(__VLS_29, new __VLS_29({
    label: "风险状态",
    width: "120",
}));
const __VLS_31 = __VLS_30({
    label: "风险状态",
    width: "120",
}, ...__VLS_functionalComponentArgsRest(__VLS_30));
__VLS_32.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_32.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    const __VLS_33 = {}.ElTag;
    /** @type {[typeof __VLS_components.ElTag, typeof __VLS_components.elTag, typeof __VLS_components.ElTag, typeof __VLS_components.elTag, ]} */ ;
    // @ts-ignore
    const __VLS_34 = __VLS_asFunctionalComponent(__VLS_33, new __VLS_33({
        type: (__VLS_ctx.getRiskType(row.deviation)),
        size: "small",
    }));
    const __VLS_35 = __VLS_34({
        type: (__VLS_ctx.getRiskType(row.deviation)),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_34));
    __VLS_36.slots.default;
    (__VLS_ctx.getRiskStatus(row.deviation));
    var __VLS_36;
}
var __VLS_32;
const __VLS_37 = {}.ElTableColumn;
/** @type {[typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, typeof __VLS_components.ElTableColumn, typeof __VLS_components.elTableColumn, ]} */ ;
// @ts-ignore
const __VLS_38 = __VLS_asFunctionalComponent(__VLS_37, new __VLS_37({
    label: "操作",
}));
const __VLS_39 = __VLS_38({
    label: "操作",
}, ...__VLS_functionalComponentArgsRest(__VLS_38));
__VLS_40.slots.default;
{
    const { default: __VLS_thisSlot } = __VLS_40.slots;
    const [{ row }] = __VLS_getSlotParams(__VLS_thisSlot);
    if (Math.abs(row.deviation) > 0.05) {
        const __VLS_41 = {}.ElButton;
        /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
        // @ts-ignore
        const __VLS_42 = __VLS_asFunctionalComponent(__VLS_41, new __VLS_41({
            ...{ 'onClick': {} },
            type: "primary",
            size: "small",
        }));
        const __VLS_43 = __VLS_42({
            ...{ 'onClick': {} },
            type: "primary",
            size: "small",
        }, ...__VLS_functionalComponentArgsRest(__VLS_42));
        let __VLS_45;
        let __VLS_46;
        let __VLS_47;
        const __VLS_48 = {
            onClick: (...[$event]) => {
                if (!(Math.abs(row.deviation) > 0.05))
                    return;
                __VLS_ctx.$emit('rebalance', row);
            }
        };
        __VLS_44.slots.default;
        var __VLS_44;
    }
}
var __VLS_40;
var __VLS_3;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {
            getDeviationClass: getDeviationClass,
            getRiskType: getRiskType,
            getRiskStatus: getRiskStatus,
        };
    },
    emits: {},
    __typeProps: {},
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    emits: {},
    __typeProps: {},
});
; /* PartiallyEnd: #4569/main.vue */
