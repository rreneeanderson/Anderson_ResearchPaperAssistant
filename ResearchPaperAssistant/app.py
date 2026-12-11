import streamlit as st
#measure how long it run
import time
#unique ID for each PDF
import hashlib

from paper_assistant import extract_pdf_text, ask_ollama


# Sets up the Streamlit webpage
st.set_page_config(
    page_title="Research Paper Assistant",
    layout="centered"
)

# Shows the main title at the top of the app
st.title("Research Paper Assistant")
# Gives the user a short explanation of what the app does
st.write("Upload a research paper and ask questions about it.")

# Sets the largest paper size the app will accept
# This is an estimate because Ollama measures context in tokens, not characters
MAX_DOCUMENT_CHARACTERS = 40000

# Keeps the extracted paper text saved when Streamlit reruns the app
if "paper_text" not in st.session_state:
    st.session_state.paper_text = None

# Keeps the PDF name, page count, and character count saved
if "document_info" not in st.session_state:
    st.session_state.document_info = None

# Keeps the user's questions and Ollama's answers saved as chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Keeps a unique ID for the uploaded PDF
# This helps the app know if the user uploads a different paper
if "document_id" not in st.session_state:
    st.session_state.document_id = None

# Adds a Settings section to the sidebar
st.sidebar.header("Settings")

# Lets the user choose which Ollama model will answer the questions
model_name = st.sidebar.text_input(
    "Ollama Model",
    value="qwen3:1.7b"
)

# Clears the conversation but keeps the uploaded paper loaded
if st.sidebar.button("Clear Conversation"):

    # Removes the saved questions and answers
    st.session_state.messages = []
    # Reruns the app so the cleared chat disappears from the screen
    st.rerun()

# Lets the user upload a PDF research paper
uploaded_file = st.file_uploader(
    "Upload a research paper",
    type=["pdf"]
)

# Only runs this section when a PDF has been uploaded
if uploaded_file is not None:

    try:
        # Reads the uploaded PDF as bytes
        # We use the bytes to create a unique ID for the file
        file_bytes = uploaded_file.getvalue()

        # Creates a unique ID for this PDF
        # If the ID changes, the app knows a different PDF was uploaded
        new_document_id = hashlib.md5(file_bytes).hexdigest()

        # Only extracts the PDF again if a different file was uploaded
        if new_document_id != st.session_state.document_id:

            # Uses our PDF function to get the paper text and page count
            paper_text, page_count = extract_pdf_text(uploaded_file)

            # Counts how many characters were extracted from the paper
            character_count = len(paper_text)

            # Checks if the paper is too large for our current context limit
            if character_count > MAX_DOCUMENT_CHARACTERS:

                # Shows an error instead of silently cutting off part of the paper
                st.error(
                    f"This paper is too large. "
                    f"It has {character_count} characters. "
                    f"The current limit is {MAX_DOCUMENT_CHARACTERS} characters."
                )

                # Clears the saved paper information because the file is too large
                st.session_state.paper_text = None
                st.session_state.document_info = None
                st.session_state.document_id = None
                st.session_state.messages = []

            else:
                # Saves the extracted paper text so we can use it for questions
                st.session_state.paper_text = paper_text

                # Saves basic information about the uploaded PDF
                st.session_state.document_info = {
                    "filename": uploaded_file.name,
                    "pages": page_count,
                    "characters": character_count
                }

                # Saves the PDF ID so the same file is not extracted again
                st.session_state.document_id = new_document_id

                # Clears the old chat because a new paper should start a new conversation
                st.session_state.messages = []

                # Lets the user know the paper loaded successfully
                st.success("Research paper loaded successfully.")

    except ValueError as error:
        # Shows this error when the PDF does not contain readable text
        st.error(str(error))

    except Exception as error:
        # Handles other PDF errors so the whole app does not crash
        st.error(f"Could not read the PDF: {error}")


# Shows document information after a paper has been loaded
if st.session_state.document_info is not None:

    # Makes the saved document information easier to use below
    info = st.session_state.document_info

    st.subheader("Document Information")

    # Displays the PDF name, number of pages, and extracted character count
    st.write(f"Filename: {info['filename']}")
    st.write(f"Pages: {info['pages']}")
    st.write(f"Characters: {info['characters']}")

    # Lets the user open a section to see the actual extracted PDF text
    with st.expander("View Extracted Text"):

        # Displays the text that pypdf extracted from the paper
        st.text(st.session_state.paper_text)

# Goes through the saved chat history and displays each old message
for message in st.session_state.messages:

    # Uses the saved role to decide if the message is from the user or assistant
    with st.chat_message(message["role"]):
        st.write(message["content"])

        # Shows response time only for messages that have one saved
        if "response_time" in message:
            st.caption(
                f"Response time: {message['response_time']:.2f} seconds"
            )

# Only shows the question box after a paper has been loaded
if st.session_state.paper_text is not None:

    # Creates the chat box where the user types a question
    question = st.chat_input(
        "Ask a question about the research paper"
    )
    # Runs after the user submits a question
    if question:
        # Removes unnecessary spaces from the beginning and end
        question = question.strip()

        # Makes sure the user did not submit an empty question
        if question:
            # Saves the user's question in the conversation history
            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )
            # Displays the user's question in the chat
            with st.chat_message("user"):
                st.write(question)
            # Creates the assistant side of the chat
            with st.chat_message("assistant"):

                try:
                    # Shows a loading message while Ollama works on the answer
                    with st.spinner("Thinking..."):

                        # Records the time before sending the question to Ollama
                        start_time = time.perf_counter()

                        # Sends the full saved paper, the question, and selected model to Ollama
                        answer = ask_ollama(
                            st.session_state.paper_text,
                            question,
                            model_name
                        )

                        # Records the time after Ollama finishes
                        end_time = time.perf_counter()

                        # Calculates how many seconds Ollama took to answer
                        response_time = end_time - start_time

                    # Displays Ollama's answer
                    st.write(answer)

                    # Displays how long the answer took
                    st.caption(
                        f"Response time: {response_time:.2f} seconds"
                    )

                    # Saves Ollama's answer and response time in the chat history
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "response_time": response_time
                        }
                    )

                except Exception as error:
                    # Shows a simple message if Ollama is not working
                    st.error(
                        "Ollama could not answer the question. "
                        "Make sure Ollama is running and the model is installed."
                    )

                    # Shows the actual technical error underneath for troubleshooting
                    st.caption(f"Error details: {error}")