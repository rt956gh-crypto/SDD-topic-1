from dotenv import load_dotenv
import gradio as gr
import config
import logic

load_dotenv()


def build_app() -> gr.Blocks:
    with gr.Blocks(title="AI 宿舍報修系統") as demo:
        gr.Markdown("# AI 宿舍報修系統")
        gr.Markdown("使用說明：請填寫房號與報修描述，可選擇是否使用 AI 自動分類與緊急程度評估。")

        with gr.Tab("新增報修"):
            desc_input = gr.Textbox(label="報修描述", placeholder="例如：A棟三樓走廊的燈不亮了", lines=3)
            use_fake = gr.Checkbox(label="使用假 AI（離線/測試用）", value=False)
            submit_btn = gr.Button("送出報修")
            create_msg = gr.Textbox(label="系統訊息", interactive=False)
            submit_btn.click(
                fn=lambda desc, fake: logic.create_repair_order(desc, use_fake_ai=fake),
                inputs=[desc_input, use_fake],
                outputs=create_msg,
            )

        with gr.Tab("查詢報修單"):
            cat_filter = gr.Dropdown(choices=["全部"] + config.CATEGORIES, value="全部", label="類別篩選")
            query_btn = gr.Button("查詢")
            query_msg = gr.Textbox(label="提示", interactive=False)
            result_table = gr.Dataframe(
                headers=["單號", "描述", "類別", "緊急程度", "棟別", "狀態"],
                interactive=False,
            )
            query_btn.click(
                fn=logic.query_repair_orders,
                inputs=cat_filter,
                outputs=[query_msg, result_table],
            )

        with gr.Tab("更新狀態"):
            order_id_input = gr.Number(label="單號", precision=0)
            status_select = gr.Dropdown(choices=config.STATUSES, value="處理中", label="新狀態")
            update_btn = gr.Button("更新狀態")
            update_msg = gr.Textbox(label="系統訊息", interactive=False)
            update_btn.click(
                fn=logic.update_repair_status_logic,
                inputs=[order_id_input, status_select],
                outputs=update_msg,
            )

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch()