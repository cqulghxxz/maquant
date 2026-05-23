interface Props {
    title: string;
    headerColor?: string;
    conditions: string[];
    action: string;
    actionColor?: string;
    triggered?: boolean;
    buttonText?: string;
    buttonType?: 'danger' | 'warning' | 'success';
}
declare const _default: import("vue").DefineComponent<Props, {}, {}, {}, {}, import("vue").ComponentOptionsMixin, import("vue").ComponentOptionsMixin, {
    execute: (...args: any[]) => void;
}, string, import("vue").PublicProps, Readonly<Props> & Readonly<{
    onExecute?: ((...args: any[]) => any) | undefined;
}>, {
    headerColor: string;
    actionColor: string;
    triggered: boolean;
    buttonText: string;
    buttonType: "danger" | "warning" | "success";
}, {}, {}, {}, string, import("vue").ComponentProvideOptions, false, {}, any>;
export default _default;
