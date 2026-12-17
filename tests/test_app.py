from pathlib import Path

from streamlit.testing.v1 import AppTest

from src.generate_data import generate_data


def test_dashboard_renders_with_uploaded_dataset():
    app_path = Path(__file__).parents[1] / "app.py"
    app = AppTest.from_file(str(app_path), default_timeout=15).run()

    csv_data = generate_data(4).to_csv(index=False).encode("utf-8")
    app.file_uploader[0].upload("orders.csv", csv_data).run()

    assert not app.exception
    assert app.metric[1].value == "4"
    assert len(app.get("plotly_chart")) == 4
