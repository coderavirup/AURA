import customtkinter as ctk
import webbrowser

from modules.planner import process
from modules.voice import listen
from modules.tts import speak


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class AURAApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("AURA")
        self.geometry("1200x750")
        self.minsize(900, 600)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.is_listening = False

        # ==========================================
        # SIDEBAR
        # ==========================================

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            rowspan=3,
            sticky="nsew"
        )

        self.sidebar.grid_rowconfigure(
            5,
            weight=1
        )

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="✦ AURA",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.logo.pack(
            padx=20,
            pady=(30, 25)
        )

        self.new_chat_button = ctk.CTkButton(
            self.sidebar,
            text="＋  New Chat",
            height=42,
            command=self.new_chat
        )

        self.new_chat_button.pack(
            padx=20,
            pady=5,
            fill="x"
        )

        self.history_label = ctk.CTkLabel(
            self.sidebar,
            text="CHATS",
            anchor="w",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        self.history_label.pack(
            padx=25,
            pady=(25, 10),
            fill="x"
        )

        self.chat_history = ctk.CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent"
        )

        self.chat_history.pack(
            fill="both",
            expand=True,
            padx=10
        )

        self.chat_button = ctk.CTkButton(
            self.chat_history,
            text="Current Chat",
            anchor="w",
            fg_color="transparent",
            hover_color=("gray75", "gray25")
        )

        self.chat_button.pack(
            fill="x",
            pady=3
        )

        self.settings_button = ctk.CTkButton(
            self.sidebar,
            text="⚙  Settings",
            height=40,
            fg_color="transparent",
            hover_color=("gray75", "gray25"),
            command=self.show_settings
        )

        self.settings_button.pack(
            padx=20,
            pady=(10, 20),
            fill="x"
        )

        # ==========================================
        # HEADER
        # ==========================================

        self.header = ctk.CTkFrame(
            self,
            height=65,
            corner_radius=0
        )

        self.header.grid(
            row=0,
            column=1,
            sticky="ew"
        )

        self.header.grid_columnconfigure(
            0,
            weight=1
        )

        self.header_title = ctk.CTkLabel(
            self.header,
            text="AI Personal Assistant",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        self.header_title.grid(
            row=0,
            column=0,
            padx=25,
            pady=18,
            sticky="w"
        )

        self.status = ctk.CTkLabel(
            self.header,
            text="● Online",
            font=ctk.CTkFont(
                size=13
            )
        )

        self.status.grid(
            row=0,
            column=1,
            padx=25
        )

        # ==========================================
        # CHAT AREA
        # ==========================================

        self.chat_area = ctk.CTkScrollableFrame(
            self,
            corner_radius=0,
            fg_color="transparent"
        )

        self.chat_area.grid(
            row=1,
            column=1,
            sticky="nsew",
            padx=20,
            pady=15
        )

        # ==========================================
        # INPUT AREA
        # ==========================================

        self.input_container = ctk.CTkFrame(
            self,
            height=80,
            corner_radius=18
        )

        self.input_container.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=20,
            pady=(0, 20)
        )

        self.input_container.grid_columnconfigure(
            0,
            weight=1
        )

        self.entry = ctk.CTkEntry(
            self.input_container,
            placeholder_text="Ask AURA anything...",
            height=48,
            border_width=0,
            font=ctk.CTkFont(
                size=15
            )
        )

        self.entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(15, 10),
            pady=15
        )

        # ==========================================
        # VOICE BUTTON
        # ==========================================

        self.voice_button = ctk.CTkButton(
            self.input_container,
            text="🎤",
            width=55,
            height=48,
            corner_radius=12,
            command=self.start_voice
        )

        self.voice_button.grid(
            row=0,
            column=1,
            padx=(0, 8),
            pady=15
        )

        # ==========================================
        # SEND BUTTON
        # ==========================================

        self.send_button = ctk.CTkButton(
            self.input_container,
            text="➤",
            width=60,
            height=48,
            corner_radius=12,
            command=self.send_message
        )

        self.send_button.grid(
            row=0,
            column=2,
            padx=(0, 15),
            pady=15
        )

        self.entry.bind(
            "<Return>",
            self.send_message
        )

        # ==========================================
        # WELCOME
        # ==========================================

        self.add_message(
            "AURA",
            "Hello! I'm AURA.\nHow can I help you today?"
        )

    # ==========================================
    # NORMAL MESSAGE
    # ==========================================

    def add_message(
        self,
        sender,
        message
    ):

        outer = ctk.CTkFrame(
            self.chat_area,
            fg_color="transparent"
        )

        outer.pack(
            fill="x",
            pady=7
        )

        if sender == "You":

            bubble_color = (
                "#dbeafe",
                "#1e3a5f"
            )

            anchor = "e"

        else:

            bubble_color = (
                "#f1f5f9",
                "#20252b"
            )

            anchor = "w"

        bubble = ctk.CTkFrame(
            outer,
            corner_radius=15,
            fg_color=bubble_color
        )

        bubble.pack(
            anchor=anchor,
            padx=10
        )

        name = ctk.CTkLabel(
            bubble,
            text=sender,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        name.pack(
            anchor="w",
            padx=15,
            pady=(10, 2)
        )

        text = ctk.CTkLabel(
            bubble,
            text=message,
            justify="left",
            anchor="w",
            wraplength=750,
            font=ctk.CTkFont(
                size=14
            )
        )

        text.pack(
            padx=15,
            pady=(0, 12)
        )

        self.after(
            100,
            self.scroll_to_bottom
        )

        return outer

    # ==========================================
    # YOUTUBE CARDS
    # ==========================================

    def add_youtube_results(
        self,
        response
    ):

        lines = response.splitlines()

        results = []

        current = {}

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # ==========================================
            # FIXED YOUTUBE RESULT DETECTION
            # ==========================================

            if (
                ". " in line
                and line.split(
                    ". ",
                    1
                )[0].isdigit()
            ):

                if current:

                    results.append(
                        current
                    )

                title = line.split(
                    ". ",
                    1
                )[1]

                current = {
                    "title": title
                }

            elif line.startswith(
                "Channel:"
            ):

                current["channel"] = line.replace(
                    "Channel:",
                    "",
                    1
                ).strip()

            elif line.startswith(
                "Views:"
            ):

                current["views"] = line.replace(
                    "Views:",
                    "",
                    1
                ).strip()

            elif line.startswith(
                "Likes:"
            ):

                current["likes"] = line.replace(
                    "Likes:",
                    "",
                    1
                ).strip()

            elif line.startswith(
                "Comments:"
            ):

                current["comments"] = line.replace(
                    "Comments:",
                    "",
                    1
                ).strip()

            elif line.startswith(
                "Published:"
            ):

                current["published"] = line.replace(
                    "Published:",
                    "",
                    1
                ).strip()

            elif line.startswith(
                "Link:"
            ):

                current["link"] = line.replace(
                    "Link:",
                    "",
                    1
                ).strip()

        if current:

            results.append(
                current
            )

        # ==========================================
        # HEADER
        # ==========================================

        header = ctk.CTkLabel(
            self.chat_area,
            text=f"🎬 YouTube Results ({len(results)})",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        header.pack(
            anchor="w",
            padx=10,
            pady=(10, 15)
        )

        # ==========================================
        # VIDEO CARDS
        # ==========================================

        for video in results:

            self.create_youtube_card(
                video
            )

        self.after(
            100,
            self.scroll_to_bottom
        )

    # ==========================================
    # YOUTUBE CARD
    # ==========================================

    def create_youtube_card(
        self,
        video
    ):

        card = ctk.CTkFrame(
            self.chat_area,
            corner_radius=15
        )

        card.pack(
            fill="x",
            padx=10,
            pady=7
        )

        title = video.get(
            "title",
            "YouTube Video"
        )

        channel = video.get(
            "channel",
            "Unknown Channel"
        )

        views = video.get(
            "views",
            "N/A"
        )

        likes = video.get(
            "likes",
            "N/A"
        )

        comments = video.get(
            "comments",
            "N/A"
        )

        link = video.get(
            "link",
            ""
        )

        title_label = ctk.CTkLabel(
            card,
            text=f"▶  {title}",
            anchor="w",
            justify="left",
            wraplength=700,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            )
        )

        title_label.pack(
            fill="x",
            padx=18,
            pady=(15, 5)
        )

        channel_label = ctk.CTkLabel(
            card,
            text=f"Channel: {channel}",
            anchor="w"
        )

        channel_label.pack(
            fill="x",
            padx=18,
            pady=2
        )

        stats_label = ctk.CTkLabel(
            card,
            text=(
                f"👁 {views} views    "
                f"👍 {likes} likes    "
                f"💬 {comments} comments"
            ),
            anchor="w"
        )

        stats_label.pack(
            fill="x",
            padx=18,
            pady=5
        )

        watch_button = ctk.CTkButton(
            card,
            text="▶  Watch on YouTube",
            width=180,
            command=lambda url=link: self.open_link(url)
        )

        watch_button.pack(
            anchor="w",
            padx=18,
            pady=(5, 15)
        )

    # ==========================================
    # OPEN LINK
    # ==========================================

    def open_link(
        self,
        url
    ):

        if url:

            webbrowser.open(
                url
            )

    # ==========================================
    # RESPONSE HELPERS
    # ==========================================

    def get_clean_task_results(
        self,
        response
    ):

        """
        Remove internal Task 1 / Task 2 labels from
        the user-facing response.

        AURA can still use the raw result internally,
        but the UI should never expose the agent's
        execution steps to the user.
        """

        response = str(response or "").strip()

        if not response:
            return []

        lines = response.splitlines()

        cleaned = []
        current = []

        for line in lines:

            stripped = line.strip()

            if stripped.lower().startswith("task ") and ":" in stripped:

                if current:
                    cleaned.append(
                        "\n".join(current).strip()
                    )
                    current = []

                current.append(
                    stripped.split(":", 1)[1].strip()
                )

            else:

                current.append(line)

        if current:
            cleaned.append(
                "\n".join(current).strip()
            )

        return [
            item
            for item in cleaned
            if item
        ]

    def find_youtube_results(
        self,
        response
    ):

        response = str(response or "")

        marker = "YouTube results for"

        start = response.lower().find(
            marker.lower()
        )

        if start == -1:
            return None

        youtube_text = response[start:]

        # Only pass the YouTube block to the card parser.
        stop_markers = [
            "\nSearching Google for:",
            "\nGitHub results for",
            "\nWeather in"
        ]

        positions = []

        for stop_marker in stop_markers:
            position = youtube_text.lower().find(
                stop_marker.lower()
            )

            if position != -1:
                positions.append(position)

        if positions:
            youtube_text = youtube_text[:min(positions)]

        return youtube_text.strip()

    def is_multi_step_response(
        self,
        response
    ):

        response = str(response or "").strip()

        if not response:
            return False

        lower = response.lower()

        # The current task_manager no longer adds Task 1 / Task 2
        # labels. A YouTube result block can therefore appear after
        # another action such as "Opening YouTube".
        if "youtube results for" in lower:
            return True

        # Keep compatibility with the older labelled format.
        if (
            lower.startswith("task 1:")
            or "\n\ntask " in lower
            or "\ntask " in lower
        ):
            return True

        # Other multi-tool output without Task labels.
        markers = [
            "searching google for:",
            "github results for",
            "weather in",
        ]

        return sum(marker in lower for marker in markers) >= 2

    # ==========================================
    # DISPLAY RESPONSE
    # ==========================================

    def display_response(
        self,
        response
    ):

        response = str(
            response or ""
        ).strip()

        if not response:
            self.add_message(
                "AURA",
                "I couldn't complete that request."
            )
            return

        # --------------------------------------------------
        # MULTI-STEP RESPONSE
        # --------------------------------------------------
        #
        # The agent may return:
        #
        # Task 1: Opening YouTube...
        #
        # Task 2: YouTube results for machine learning
        # 1. ...
        # Link: ...
        #
        # The user should NEVER see those internal labels.
        # We extract useful visual results and replace the
        # rest with a natural assistant message.
        # --------------------------------------------------

        if self.is_multi_step_response(
            response
        ):

            youtube_results = self.find_youtube_results(
                response
            )

            if youtube_results:

                self.add_youtube_results(
                    youtube_results
                )

                self.add_message(
                    "AURA",
                    "Done — I found some YouTube videos for you."
                )

                return

            self.add_message(
                "AURA",
                "Done — I completed the requested tasks."
            )

            return

        # --------------------------------------------------
        # NORMAL YOUTUBE RESPONSE
        # --------------------------------------------------

        if response.startswith(
            "YouTube results for"
        ):

            self.add_youtube_results(
                response
            )

            return

        # --------------------------------------------------
        # NORMAL RESPONSE
        # --------------------------------------------------

        self.add_message(
            "AURA",
            response
        )

    # ==========================================
    # TEXT TO SPEECH
    # ==========================================

    def speak_response(
        self,
        response
    ):

        if not response:

            return

        response = str(
            response or ""
        ).strip()

        # --------------------------------------------------
        # MULTI-STEP RESPONSE
        # --------------------------------------------------

        if self.is_multi_step_response(
            response
        ):

            youtube_results = self.find_youtube_results(
                response
            )

            if youtube_results:

                message = (
                    "Done. I found some "
                    "YouTube videos for you."
                )

            else:

                message = (
                    "Done. I completed "
                    "the requested tasks."
                )

        # --------------------------------------------------
        # YOUTUBE RESPONSE
        # --------------------------------------------------

        elif response.startswith(
            "YouTube results for"
        ):

            message = (
                "I found some YouTube "
                "videos for you."
            )

        # --------------------------------------------------
        # NORMAL RESPONSE
        # --------------------------------------------------

        else:

            message = response

        try:

            print(
                "AURA TTS:",
                message
            )

            speak(
                message
            )

        except Exception as error:

            print(
                "TTS Error:",
                error
            )

    # ==========================================
    # SCROLL
    # ==========================================

    def scroll_to_bottom(
        self
    ):

        try:

            self.chat_area._parent_canvas.yview_moveto(
                1.0
            )

        except:

            pass

    # ==========================================
    # SEND MESSAGE
    # ==========================================

    def send_message(
        self,
        event=None
    ):

        prompt = self.entry.get().strip()

        if not prompt:

            return

        self.entry.delete(
            0,
            "end"
        )

        self.process_prompt(
            prompt
        )

    # ==========================================
    # PROCESS PROMPT
    # ==========================================

    def process_prompt(
        self,
        prompt
    ):

        self.add_message(
            "You",
            prompt
        )

        thinking = self.add_message(
            "AURA",
            "🧠 Thinking..."
        )

        self.send_button.configure(
            state="disabled"
        )

        self.voice_button.configure(
            state="disabled"
        )

        self.status.configure(
            text="● Thinking..."
        )

        self.update()

        try:

            reply = process(
                prompt
            )

            thinking.destroy()

            self.display_response(
                reply
            )

            # ==========================================
            # SPEAK RESPONSE
            # ==========================================

            self.speak_response(
                reply
            )

            self.status.configure(
                text="● Online"
            )

        except Exception as error:

            thinking.destroy()

            error_message = (
                f"Something went wrong:\n{error}"
            )

            self.add_message(
                "AURA",
                error_message
            )

            self.status.configure(
                text="● Error"
            )

            # Speak error too
            try:

                self.speak_response(
                    error_message
                )

            except:

                pass

        self.send_button.configure(
            state="normal"
        )

        self.voice_button.configure(
            state="normal"
        )

        self.entry.focus()

    # ==========================================
    # START VOICE
    # ==========================================

    def start_voice(
        self
    ):

        if self.is_listening:

            return

        self.is_listening = True

        self.voice_button.configure(
            text="🔴",
            state="disabled"
        )

        self.send_button.configure(
            state="disabled"
        )

        self.status.configure(
            text="● Listening..."
        )

        self.add_message(
            "AURA",
            "🎤 Listening..."
        )

        thread = ctk.CTkFrame

        import threading

        worker = threading.Thread(
            target=self.voice_worker,
            daemon=True
        )

        worker.start()

    # ==========================================
    # VOICE WORKER
    # ==========================================

    def voice_worker(
        self
    ):

        try:

            prompt = listen()

            self.after(
                0,
                lambda: self.voice_result(
                    prompt
                )
            )

        except Exception as error:

            self.after(
                0,
                lambda: self.voice_error(
                    error
                )
            )

    # ==========================================
    # VOICE RESULT
    # ==========================================

    def voice_result(
        self,
        prompt
    ):

        self.is_listening = False

        self.voice_button.configure(
            text="🎤",
            state="normal"
        )

        self.send_button.configure(
            state="normal"
        )

        if not prompt:

            self.status.configure(
                text="● Online"
            )

            self.add_message(
                "AURA",
                "I couldn't understand that. Please try again."
            )

            return

        self.entry.delete(
            0,
            "end"
        )

        self.status.configure(
            text="● Thinking..."
        )

        self.process_prompt(
            prompt
        )

    # ==========================================
    # VOICE ERROR
    # ==========================================

    def voice_error(
        self,
        error
    ):

        self.is_listening = False

        self.voice_button.configure(
            text="🎤",
            state="normal"
        )

        self.send_button.configure(
            state="normal"
        )

        self.status.configure(
            text="● Error"
        )

        error_message = (
            f"Voice error:\n{error}"
        )

        self.add_message(
            "AURA",
            error_message
        )

    # ==========================================
    # NEW CHAT
    # ==========================================

    def new_chat(
        self
    ):

        for widget in self.chat_area.winfo_children():

            widget.destroy()

        self.add_message(
            "AURA",
            "New conversation started.\nHow can I help?"
        )

    # ==========================================
    # SETTINGS
    # ==========================================

    def show_settings(
        self
    ):

        settings = ctk.CTkToplevel(
            self
        )

        settings.title(
            "AURA Settings"
        )

        settings.geometry(
            "400x300"
        )

        title = ctk.CTkLabel(
            settings,
            text="AURA Settings",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        title.pack(
            pady=25
        )

        appearance = ctk.CTkLabel(
            settings,
            text="Appearance"
        )

        appearance.pack(
            pady=(10, 5)
        )

        mode = ctk.CTkOptionMenu(
            settings,
            values=[
                "Dark",
                "Light",
                "System"
            ],
            command=self.change_theme
        )

        mode.set(
            "Dark"
        )

        mode.pack()

    # ==========================================
    # THEME
    # ==========================================

    def change_theme(
        self,
        value
    ):

        ctk.set_appearance_mode(
            value.lower()
        )


if __name__ == "__main__":

    app = AURAApp()

    app.mainloop()