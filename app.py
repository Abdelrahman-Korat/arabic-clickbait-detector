
import gradio as gr
from predict import predict_clickbait


def analyze_title(title):

    if not title or not title.strip():
        return "يرجى إدخال عنوان أولاً", "", ""

    try:
        result = predict_clickbait(title)

        prediction = result["prediction"]
        probability = result["clickbait_probability"]
        confidence = result["confidence"]

        prediction_ar = (
            "عنوان Clickbait"
            if prediction == "Clickbait"
            else "عنوان عادي"
        )

        return (
            prediction_ar,
            f"{probability * 100:.2f}%",
            confidence
        )

    except Exception as e:
        return f"حدث خطأ: {str(e)}", "", ""


with gr.Blocks() as demo:

    gr.Markdown(
        """
        # Arabic Clickbait Detector

        ### اكتشف ما إذا كان العنوان العربي مثيراً للفضول أو مضللاً بشكل مبالغ فيه.

        أدخل أي عنوان عربي للحصول على تحليل فوري.
        """
    )

    title_input = gr.Textbox(
        label="أدخل العنوان العربي",
        placeholder="اكتب العنوان هنا...",
        lines=2
    )

    analyze_button = gr.Button("تحليل العنوان", variant="primary")

    prediction_output = gr.Textbox(label="التصنيف")
    probability_output = gr.Textbox(label="احتمال Clickbait")
    confidence_output = gr.Textbox(label="مستوى الثقة")

    analyze_button.click(
        fn=analyze_title,
        inputs=title_input,
        outputs=[
            prediction_output,
            probability_output,
            confidence_output
        ]
    )

    gr.Examples(
        examples=[
            ["لن تصدق ماذا حدث في المباراة!"],
            ["شرح مفصل لأهم دروس الرياضيات"],
            ["سر خطير سيغير حياتك تماماً"]
        ],
        inputs=title_input
    )


if __name__ == "__main__":
    demo.launch(
        share=True,
        theme=gr.themes.Soft()
    )
