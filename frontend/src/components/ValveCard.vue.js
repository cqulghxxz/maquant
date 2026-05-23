import { computed } from 'vue';
const props = withDefaults(defineProps(), {
    headerColor: '#ff4d4f',
    actionColor: '#ff4d4f',
    triggered: false,
    buttonText: '执行',
    buttonType: 'danger'
});
const __VLS_emit = defineEmits(['execute']);
debugger; /* PartiallyEnd: #3632/scriptSetup.vue */
const __VLS_withDefaultsArg = (function (t) { return t; })({
    headerColor: '#ff4d4f',
    actionColor: '#ff4d4f',
    triggered: false,
    buttonText: '执行',
    buttonType: 'danger'
});
const __VLS_ctx = {};
let __VLS_components;
let __VLS_directives;
// CSS variable injection 
// CSS variable injection end 
const __VLS_0 = {}.ElCard;
/** @type {[typeof __VLS_components.ElCard, typeof __VLS_components.elCard, typeof __VLS_components.ElCard, typeof __VLS_components.elCard, ]} */ ;
// @ts-ignore
const __VLS_1 = __VLS_asFunctionalComponent(__VLS_0, new __VLS_0({
    shadow: "hover",
    ...{ class: "valve-card" },
}));
const __VLS_2 = __VLS_1({
    shadow: "hover",
    ...{ class: "valve-card" },
}, ...__VLS_functionalComponentArgsRest(__VLS_1));
var __VLS_4 = {};
__VLS_3.slots.default;
{
    const { header: __VLS_thisSlot } = __VLS_3.slots;
    __VLS_asFunctionalElement(__VLS_intrinsicElements.span, __VLS_intrinsicElements.span)({
        ...{ style: ({ color: __VLS_ctx.headerColor, fontWeight: 'bold' }) },
    });
    (__VLS_ctx.title);
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.div, __VLS_intrinsicElements.div)({
    ...{ class: "valve-content" },
});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.ul, __VLS_intrinsicElements.ul)({});
for (const [condition, idx] of __VLS_getVForSourceType((__VLS_ctx.conditions))) {
    __VLS_asFunctionalElement(__VLS_intrinsicElements.li, __VLS_intrinsicElements.li)({
        key: (idx),
    });
    (condition);
}
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.strong, __VLS_intrinsicElements.strong)({});
__VLS_asFunctionalElement(__VLS_intrinsicElements.p, __VLS_intrinsicElements.p)({
    ...{ style: ({ color: __VLS_ctx.actionColor }) },
});
(__VLS_ctx.action);
if (__VLS_ctx.triggered) {
    const __VLS_5 = {}.ElButton;
    /** @type {[typeof __VLS_components.ElButton, typeof __VLS_components.elButton, typeof __VLS_components.ElButton, typeof __VLS_components.elButton, ]} */ ;
    // @ts-ignore
    const __VLS_6 = __VLS_asFunctionalComponent(__VLS_5, new __VLS_5({
        ...{ 'onClick': {} },
        type: (__VLS_ctx.buttonType),
        size: "small",
    }));
    const __VLS_7 = __VLS_6({
        ...{ 'onClick': {} },
        type: (__VLS_ctx.buttonType),
        size: "small",
    }, ...__VLS_functionalComponentArgsRest(__VLS_6));
    let __VLS_9;
    let __VLS_10;
    let __VLS_11;
    const __VLS_12 = {
        onClick: (...[$event]) => {
            if (!(__VLS_ctx.triggered))
                return;
            __VLS_ctx.$emit('execute');
        }
    };
    __VLS_8.slots.default;
    (__VLS_ctx.buttonText);
    var __VLS_8;
}
var __VLS_3;
/** @type {__VLS_StyleScopedClasses['valve-card']} */ ;
/** @type {__VLS_StyleScopedClasses['valve-content']} */ ;
var __VLS_dollars;
const __VLS_self = (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    emits: {},
    __typeProps: {},
    props: {},
});
export default (await import('vue')).defineComponent({
    setup() {
        return {};
    },
    emits: {},
    __typeProps: {},
    props: {},
});
; /* PartiallyEnd: #4569/main.vue */
