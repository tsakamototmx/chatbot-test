import os
import requests
import streamlit as st

API_URL_DEFAULT = "http://127.0.0.1:8000/chat"


def main() -> None:
    st.set_page_config(page_title="Simple Chat (OpenAI)", page_icon=":speech_balloon:")
    st.title("Simple Chat (OpenAI + Streamlit)")

    st.markdown(
        """
        OpenAI API を使った **超シンプルなチャットデモ** です。

        1. 別ターミナルで `uvicorn api:app --reload` を実行して API サーバーを起動してください  
        2. 下のフォームからメッセージを送信すると、API 経由で OpenAI に問い合わせて結果を表示します
        """
    )

    api_url = st.text_input("APIのURL", os.getenv("CHAT_API_URL", API_URL_DEFAULT))

    # session_state 初期化
    if "user_message" not in st.session_state:
        st.session_state.user_message = ""

    col1, col2 = st.columns([1,1])

    # 送信ボタン
    with col1:
        send = st.button("送信", type="primary")

    # セッションクリアボタン
    with col2:
        if st.button("セッションクリア"):
            st.session_state.clear()
            st.rerun()

    user_message = st.text_area(
        "メッセージを入力",
        height=120,
        key="user_message"
    )

    if send:
        if not user_message.strip():
            st.warning("メッセージを入力してください。")
            return

        with st.spinner("AIに問い合わせ中..."):
            try:
                response = requests.post(
                    api_url,
                    json={"message": user_message},
                    timeout=30,
                )
            except requests.RequestException as e:
                st.error(f"APIへの接続に失敗しました: {e}")
                st.info("API サーバー (uvicorn api:app --reload) が起動しているか確認してください。")
                return

            if response.status_code != 200:
                st.error(f"APIエラー: status={response.status_code}")
                try:
                    detail = response.json()
                    st.code(detail, language="json")
                except Exception:
                    st.write(response.text)
                return

            data = response.json()
            reply = data.get("reply", "")

            st.subheader("回答")
            st.markdown(reply)


if __name__ == "__main__":
    main()