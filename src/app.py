import gradio as gr
from yt_dlp.utils import DownloadError

from .downloader import download_audio_mp3


def download_from_ui(
    url: str,
    quality: str,
    best: bool,
    filename: str,
    output_dir: str,
) -> tuple[str, str]:
    if not url or not url.strip():
        raise gr.Error("Pega el enlace del video para continuar.")
    if not output_dir or not output_dir.strip():
        raise gr.Error("Indica una carpeta de destino.")

    try:
        path = download_audio_mp3(
            url=url.strip(),
            output_dir=output_dir.strip(),
            filename=filename.strip() or None,
            quality=quality,
            best=best,
        )
    except (DownloadError, ValueError) as error:
        message = str(error)
        if "ffmpeg" in message.lower() or "ffprobe" in message.lower():
            message = (
                "Para convertir a MP3 necesitas instalar FFmpeg y tener "
                "`ffmpeg` y `ffprobe` disponibles en PATH. Reinicia la app "
                "después de instalarlo, o activa «Conservar el audio original»."
            )
        raise gr.Error(message) from error

    return f"Descarga completada: {path.name}", str(path.resolve())


def build_app() -> gr.Blocks:
    with gr.Blocks(
        title="AudioFlow | Descargador de audio",
        theme=gr.themes.Soft(primary_hue="orange", neutral_hue="slate"),
        css="""
        .gradio-container { max-width: 900px !important; margin: auto !important; }
        #hero { padding: 2rem 0 1.25rem; }
        #hero h1 { font-size: 2.4rem; letter-spacing: -0.04em; }
        #download-button { min-height: 3.25rem; font-weight: 700; }
        #footnote { opacity: 0.75; font-size: 0.9rem; }
        """,
    ) as app:
        gr.Markdown(
            """
            # 🎧 AudioFlow
            ### Convierte videos en audio, en unos pocos pasos.
            Pega un enlace, elige la calidad y guarda el archivo en tu equipo.
            """,
            elem_id="hero",
        )

        with gr.Group():
            url = gr.Textbox(
                label="Enlace del video",
                placeholder="https://www.youtube.com/watch?v=...",
                lines=1,
            )
            with gr.Row():
                quality = gr.Radio(
                    choices=[
                        ("Alta · 192 kbps", "high"),
                        ("Media · 128 kbps", "medium"),
                    ],
                    value="high",
                    label="Calidad MP3",
                    scale=2,
                )
                best = gr.Checkbox(
                    label="Conservar el audio original",
                    info="Evita la conversión; el formato de salida puede variar.",
                    scale=1,
                )
            with gr.Row():
                filename = gr.Textbox(
                    label="Nombre del archivo (opcional)",
                    placeholder="Se usará el título del video",
                )
                output_dir = gr.Textbox(
                    label="Carpeta de destino",
                    value="downloads",
                )
            download_button = gr.Button(
                "Descargar audio",
                variant="primary",
                elem_id="download-button",
            )

        status = gr.Markdown()
        result_file = gr.File(label="Archivo descargado")
        gr.Markdown(
            "Descarga únicamente contenido para el que tengas permiso. "
            "Se requiere `ffmpeg` para convertir a MP3.",
            elem_id="footnote",
        )

        best.change(
            fn=lambda use_original: gr.update(interactive=not use_original),
            inputs=best,
            outputs=quality,
        )
        download_button.click(
            fn=download_from_ui,
            inputs=[url, quality, best, filename, output_dir],
            outputs=[status, result_file],
        )

    return app


if __name__ == "__main__":
    build_app().queue().launch(share=False, inbrowser=True)
