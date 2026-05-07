# -*- coding: utf-8 -*-
"""
English Dictation Tutor - New Concept English Book 3 Lesson 1
 hear the sentence, then type it from memory (dictation practice).
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import pyttsx3


# New Concept English Book 3 - Lesson 1: A Puma at Large
# Each entry: (sentence, phonetics, chinese_translation)
LESSON_CONTENT = [
    (
        "A puma, a large member of the cat family, is causing a mystery in a small town in California.",
        "/ə/ /ˈpuːmə/, /ə/ /lɑːrdʒ/ /ˈmembər/ /əv/ /ðə/ /kæt/ /ˈfæməli/, /ɪz/ /ˈkɔːzɪŋ/ /ə/ /ˈmɪstəri/ /ɪn/ /ə/ /smɔːl/ /taʊn/ /ɪn/ /ˌkælɪˈfɔːrnjə/.",
        "一只美洲狮——猫科动物中较大的一员——正在加州某小镇引起悬案。"
    ),
    (
        "The animal, which is about the size of a large dog, has been seen by several people in the last two weeks.",
        "/ði/ /ˈænɪməl/, /wɪtʃ/ /ɪz/ /əˈbaʊt/ /ðə/ /saɪz/ /əv/ /ə/ /lɑːrdʒ/ /dɔːɡ/, /hæz/ /biːn/ /siːn/ /baɪ/ /ˈsɛvrəl/ /ˈpiːpl/ /ɪn/ /ðə/ /læst/ /tuː/ /wiːks/.",
        "这只动物约有一只大狗那么大，在过去的两周里已有几个人看见过它。"
    ),
    (
        "But no one can say exactly what it is.",
        "/bʌt/ /noʊ/ /wʌn/ /kæn/ /seɪ/ /ɪɡˈzæktli/ /wɒt/ /ɪt/ /ɪz/.",
        "但是谁也不能确切地说出它是什么东西。"
    ),
    (
        "The first report came from a woman who saw the animal in her garden.",
        "/ði/ /fɜːrst/ /rɪˈpɔːrt/ /keɪm/ /frɒm/ /ə/ /ˈwʊmən/ /huː/ /sɔː/ /ði/ /ˈænɪməl/ /ɪn/ /hɜːr/ /ˈɡɑːrdən/.",
        "第一个报告来自一位妇女，她在花园里看见了那只动物。"
    ),
    (
        "She said it was 'about three feet long, with a long tail and yellowish-brown fur.'",
        "/ʃiː/ /sɛd/ /ɪt/ /wɒz/ /əˈbaʊt/ /θriː/ /fiːt/ /lɒŋ/, /wɪð/ /ə/ /lɒŋ/ /teɪl/ /ænd/ /ˈjɛloʊɪʃ/-/braʊn/ /fɜːr/.'",
        "她说：'那东西大约3英尺长，拖着一条长尾巴，长着黄棕色的毛。'"
    ),
    (
        "She telephoned the police, but when they arrived, the animal had disappeared.",
        "/ʃiː/ /ˈtɛlɪfoʊnd/ /ðə/ /pəˈliːs/, /bʌt/ /wen/ /ðeɪ/ /əˈraɪvd/, /ði/ /ˈænɪməl/ /hæd/ /ˌdɪsəˈpɪərd/.",
        "她给警察打了电话，但他们到达时，那动物已经不见了。"
    ),
    (
        "The police are now searching for the puma.",
        "/ði/ /pəˈliːs/ /ɑːr/ /naʊ/ /ˈsɜːrtʃɪŋ/ /fɔːr/ /ðə/ /ˈpuːmə/.",
        "警察目前正在寻找那只美洲狮。"
    ),
    (
        "They think it may have escaped from a zoo.",
        "/ðeɪ/ /θɪŋk/ /ɪt/ /meɪ/ /hæv/ /ɪˈskeɪpt/ /frɒm/ /ə/ /zuː/.",
        "他们推测它可能是从动物园里逃出来的。"
    ),
    (
        "They have warned people not to approach the animal, as it could be dangerous.",
        "/ðeɪ/ /hæv/ /wɔːrnd/ /ˈpiːpl/ /nɒt/ /tə/ /əˈproʊtʃ/ /ði/ /ˈænɪməl/, /æz/ /ɪt/ /kʊd/ /biː/ /ˈdeɪndʒərəs/.",
        "他们已经警告人们不要靠近那只动物，因为它可能很危险。"
    ),
    (
        "'If you see it, please telephone the police immediately,' said a police spokesman.",
        "/ɪf/ /juː/ /siː/ /ɪt/, /pliːz/ /ˈtɛlɪfoʊn/ /ðə/ /pəˈliːs/ /ɪˈmiːdiətli/, /sɛd/ /ə/ /pəˈliːs/ /ˈspəʊksmən/.",
        "警方发言人说：'如果你们看见它，请立即给警察打电话。'"
    ),
    (
        "'Do not try to capture it yourself.'",
        "/duː/ /nɒt/ /traɪ/ /tə/ /ˈkæptʃər/ /ɪt/ /jɔːrˈsɛlf/'.",
        "'不要试图自己捕捉它。'"
    )
]


class EnglishDictationTutor:
    """Dictation practice: listen, then type from memory."""

    def __init__(self, root):
        self.root = root
        self.root.title("英语听写练习 - 新概念英语第三册第1课")
        self.root.geometry("800x650")
        self.root.resizable(False, False)

        self.current_index = 0
        self.total_sentences = len(LESSON_CONTENT)
        self.is_playing = False
        self.sentence_hidden = True  # Sentence initially hidden for dictation

        self._setup_ui()
        self._reset_for_new_sentence()
        # Global shortcuts (when focus is NOT on input text)
        self.root.bind('<Control-semicolon>', lambda e: self._toggle_sentence())
        self.root.bind('<Control-comma>', lambda e: self._play_sentence())

    def _setup_ui(self):
        """Build the GUI layout."""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="新概念英语第三册 第1课: A Puma at Large",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=(0, 15))

        # Instructions
        instr_label = ttk.Label(
            main_frame,
            text="步骤：1) 播放(Ctrl+,) 2) 凭记忆输入 3) 自动验证 4) Ctrl+;看原文",
            font=("Arial", 10),
            foreground="#555555",
            wraplength=750
        )
        instr_label.pack(pady=(0, 15))

        # Progress
        self.progress_label = ttk.Label(
            main_frame,
            text="",
            font=("Arial", 12, "bold")
        )
        self.progress_label.pack(pady=(0, 10))

        # Sentence display (initially hidden/masked)
        sentence_frame = ttk.Frame(main_frame, padding="0")
        sentence_frame.pack(fill=tk.X, pady=(0, 5))

        self.sentence_text = tk.Text(
            sentence_frame,
            height=4,
            width=70,
            font=("Arial", 14),
            wrap=tk.WORD,
            relief=tk.FLAT,
            borderwidth=0,
            bg="#f8f8f0",
            padx=10,
            pady=10
        )
        self.sentence_text.pack()
        self.sentence_text.config(state=tk.DISABLED)

        # Phonetics display (always visible)
        phonetics_frame = ttk.Frame(main_frame, padding="5")
        phonetics_frame.pack(fill=tk.X, pady=(0, 5))
        self.phonetics_frame = phonetics_frame  # store reference

        self.phonetics_label = ttk.Label(
            phonetics_frame,
            text="",
            font=("Consolas", 12),
            wraplength=750,
            justify=tk.CENTER,
            anchor=tk.CENTER
        )
        self.phonetics_label.pack(fill=tk.X)

        # Chinese translation display (always visible)
        translation_frame = ttk.Frame(main_frame, padding="5")
        translation_frame.pack(fill=tk.X, pady=(0, 10))
        self.translation_frame = translation_frame  # store reference

        self.translation_label = ttk.Label(
            translation_frame,
            text="",
            font=("Microsoft YaHei", 12),
            wraplength=750,
            justify=tk.CENTER,
            anchor=tk.CENTER
        )
        self.translation_label.pack(fill=tk.X)

        # Input label
        input_label = ttk.Label(
            main_frame,
            text="请根据听到的内容，输入句子：",
            font=("Arial", 12)
        )
        input_label.pack(anchor=tk.W, pady=(0, 5))

        # Input text widget (supports highlighting)
        self.input_text = tk.Text(
            main_frame,
            font=("Arial", 14),
            width=70,
            height=4,
            wrap=tk.WORD,
            relief=tk.RIDGE,
            borderwidth=2,
            padx=5,
            pady=5
        )
        self.input_text.pack(pady=(0, 15))
        # Input text bindings (shortcuts work even when focused)
        self.input_text.bind('<Control-semicolon>', lambda e: (self._toggle_sentence() or "break"))
        self.input_text.bind('<Control-comma>', lambda e: (self._play_sentence() or "break"))
        # Left/Right arrow shortcuts
        self.input_text.bind('<Left>', lambda e: (self._prev_sentence() or "break"))
        self.input_text.bind('<Right>', lambda e: (self._force_next() or "break"))
        # Key events for real-time validation
        self.input_text.bind('<KeyRelease>', self._on_key_release)
        self.input_text.bind('<<Modified>>', self._on_text_change)

        # Create text tags for highlighting
        self.input_text.tag_configure("error", foreground="white", background="red")

        # No submit button needed - real-time validation

        # Feedback label
        self.feedback_label = ttk.Label(
            main_frame,
            text="",
            font=("Arial", 12, "bold")
        )
        self.feedback_label.pack(pady=(10, 0))

        # Bottom control buttons frame
        bottom_control_frame = ttk.Frame(main_frame)
        bottom_control_frame.pack(pady=(15, 0))
        self.bottom_control_frame = bottom_control_frame  # store reference

        self.prev_btn = ttk.Button(
            bottom_control_frame,
            text="◀ 上一句",
            command=self._prev_sentence,
            width=10
        )
        self.prev_btn.pack(side=tk.LEFT, padx=5)

        self.play_btn = ttk.Button(
            bottom_control_frame,
            text="🔊播放句子 Ctrl+,",
            command=self._play_sentence,
            width=18
        )
        self.play_btn.pack(side=tk.LEFT, padx=5)

        self.toggle_btn = ttk.Button(
            bottom_control_frame,
            text="🔍显示原文 Ctrl+;",
            command=self._toggle_sentence,
            width=18
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=5)

        self.next_btn = ttk.Button(
            bottom_control_frame,
            text="下一句 ▶",
            command=self._force_next,
            width=10
        )
        self.next_btn.pack(side=tk.LEFT, padx=5)

        # Keyboard shortcuts for prev/next
        self.root.bind('<Left>', lambda e: self._prev_sentence())
        self.input_text.bind('<Left>', lambda e: (self._prev_sentence(), "break"))
        self.root.bind('<Right>', lambda e: self._force_next())
        self.input_text.bind('<Right>', lambda e: (self._force_next(), "break"))

    def _prev_sentence(self):
        """Go back to previous sentence and play it."""
        if self.current_index > 0:
            self.current_index -= 1
            self._reset_for_new_sentence()
            self.root.after(500, self._play_sentence)

    def _force_next(self):
        """Manually skip to next sentence and play it."""
        self.current_index += 1
        if self.current_index < self.total_sentences:
            self._reset_for_new_sentence()
            self.root.after(500, self._play_sentence)
        else:
            self._show_completion()

    def _on_toggle_shortcut(self, event):
        """Handle toggle shortcut event (returns 'break' to stop propagation)."""
        self._toggle_sentence()
        return "break"

    def _on_key_release(self, event):
        """Check word when space or punctuation is typed."""
        # Trigger validation on space or punctuation
        if event.keysym in ['space', 'period', 'comma', 'question', 'exclam', 'colon', 'semicolon']:
            self._validate_all_completed_words()
        # Also validate on any key for immediate feedback
        elif event.keysym not in ['Shift_L', 'Shift_R', 'Control_L', 'Control_R', 'Alt_L', 'Alt_R']:
            self._validate_all_completed_words()

    def _on_text_change(self, event):
        """Fallback validation on any text change."""
        self.input_text.edit_modified(False)
        self._validate_all_completed_words()

    def _validate_all_completed_words(self):
        """Validate all completed words (up to cursor, excluding current word)."""
        insert_idx = self.input_text.index(tk.INSERT)
        text_before = self.input_text.get("1.0", insert_idx)
        full_text = self.input_text.get("1.0", tk.END).rstrip('\n')
        self.input_text.tag_remove("error", 1.0, tk.END)
        if not text_before.strip():
            self.feedback_label.config(text="", foreground="black")
            return
        target_words = LESSON_CONTENT[self.current_index][0].split()
        words = text_before.split()
        # Exclude the word being currently typed (last word if cursor not at space)
        if text_before and not text_before.endswith((' ', '\n')):
            words_to_check = words[:-1]
        else:
            words_to_check = words
        errors = 0
        for i, word in enumerate(words_to_check):
            if i < len(target_words):
                clean_user = word.strip(",.!?:;'\"")
                clean_target = target_words[i].strip(",.!?:;'\"")
                if clean_user.lower() != clean_target.lower():
                    errors += 1
                    start_idx = self._find_word_start_idx(full_text, i)
                    end_idx = start_idx + len(word)
                    self.input_text.tag_add("error", f"1.0 + {start_idx} chars", f"1.0 + {end_idx} chars")
        if errors > 0:
            self.feedback_label.config(text=f"✗ 有 {errors} 个单词错误（红色标出）", foreground="red")
        else:
            completed = len(words_to_check)
            if completed >= len(target_words):
                self.feedback_label.config(text="✓ 完成！自动跳转...", foreground="green")
                self.root.after(1500, self._next_sentence)
            else:
                self.feedback_label.config(text="继续输入...", foreground="black")

    def _find_word_start_idx(self, text, word_index):
        """Find character index of the nth word (0-based)."""
        pos = 0
        words_found = 0
        in_word = False
        for i, ch in enumerate(text):
            if ch == ' ':
                in_word = False
                pos += 1
            else:
                if not in_word:
                    words_found += 1
                    in_word = True
                    if words_found - 1 == word_index:
                        return pos
                pos += 1
        return len(text)

    def _reset_for_new_sentence(self):
        """Reset UI for the current sentence."""
        self.progress_label.config(
            text=f"句子 {self.current_index + 1} / {self.total_sentences}"
        )
        self._hide_sentence()
        # Always update phonetics and translation
        sentence, phonetics, translation = LESSON_CONTENT[self.current_index]
        self.phonetics_label.config(text=phonetics)
        self.translation_label.config(text=translation)
        self.input_text.delete(1.0, tk.END)
        self.input_text.tag_remove("error", 1.0, tk.END)
        self.feedback_label.config(text="", foreground="black")
        self.input_text.focus_set()

    def _toggle_sentence(self):
        """Toggle sentence visibility."""
        if self.sentence_hidden:
            self._show_sentence()
        else:
            self._hide_sentence()

    def _show_sentence(self):
        """Show the current sentence."""
        sentence = LESSON_CONTENT[self.current_index][0]
        self.sentence_text.config(state=tk.NORMAL)
        self.sentence_text.delete(1.0, tk.END)
        self.sentence_text.insert(1.0, sentence)
        self.sentence_text.config(state=tk.DISABLED)
        self.toggle_btn.config(text="🙈隐藏原文 Ctrl+;")
        self.feedback_label.config(text="已显示原文（建议重新听一遍）", foreground="blue")
        self.sentence_hidden = False

    def _hide_sentence(self):
        """Hide the sentence."""
        self.sentence_text.config(state=tk.NORMAL)
        self.sentence_text.delete(1.0, tk.END)
        self.sentence_text.insert(1.0, "")
        self.sentence_text.config(state=tk.DISABLED)
        self.toggle_btn.config(text="🔍显示原文 Ctrl+;")
        self.feedback_label.config(text="")
        self.sentence_hidden = True

    def _play_sentence(self):
        """Play the current sentence using TTS."""
        if self.is_playing:
            return
        sentence = LESSON_CONTENT[self.current_index][0]
        self.is_playing = True
        self.play_btn.config(state=tk.DISABLED, text="🔊 播放中...")
        # Run TTS in separate thread to avoid blocking GUI
        threading.Thread(
            target=self._speak_thread,
            args=(sentence,),
            daemon=True
        ).start()

    def _speak_thread(self, text):
        """TTS playback using pyttsx3 (fresh engine each time)."""
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            engine.setProperty('volume', 1.0)
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("TTS错误", f"语音合成失败: {e}"))
        finally:
            self.root.after(0, self._reset_play_button)

    def _reset_play_button(self):
        """Reset play button state."""
        self.is_playing = False
        self.play_btn.config(state=tk.NORMAL, text="🔊播放句子 Ctrl+,")

    def _next_sentence(self):
        """Advance to next sentence."""
        self.current_index += 1
        if self.current_index < self.total_sentences:
            self._reset_for_new_sentence()
            # Auto-play the new sentence after a short delay
            self.root.after(500, self._play_sentence)
        else:
            self._show_completion()

    def _show_completion(self):
        """Show completion screen."""
        self.sentence_text.config(state=tk.NORMAL)
        self.sentence_text.delete(1.0, tk.END)
        self.sentence_text.insert(1.0, "🎉 恭喜！您已完成全部听写练习！")
        self.sentence_text.config(state=tk.DISABLED)

        self.progress_label.config(text="完成！")
        self.input_text.pack_forget()
        # Hide phonetics and translation frames
        self.phonetics_frame.pack_forget()
        self.translation_frame.pack_forget()
        # Hide control buttons
        self.bottom_control_frame.pack_forget()

        self.feedback_label.config(
            text="点击'重新开始'再来一遍",
            foreground="green"
        )

        restart_btn = ttk.Button(
            self.root,
            text="重新开始",
            command=self._restart
        )
        restart_btn.pack(pady=10)

    def _restart(self):
        """Reset to beginning."""
        for widget in self.root.winfo_children():
            if isinstance(widget, ttk.Button) and widget.cget("text") == "重新开始":
                widget.destroy()

        # Restore hidden frames
        self.phonetics_frame.pack()
        self.translation_frame.pack()
        self.bottom_control_frame.pack()

        if not self.input_text.winfo_manager():
            self.input_text.pack(pady=(0, 15))

        self.current_index = 0
        self._reset_for_new_sentence()


def main():
    root = tk.Tk()
    app = EnglishDictationTutor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
