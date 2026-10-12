# Start the Markdown Reader

1. Open a terminal in this workspace's root folder (the folder containing `README.md`).
2. Start the local server:

   ```powershell
   uv run --with markdown python course-plans/serve_workspace.py
   ```

3. Open [http://127.0.0.1:8765/](http://127.0.0.1:8765/) in your browser. Markdown files, including course materials and repository README files, will render as readable pages.
4. Keep the terminal open while you use the reader. Press `Ctrl+C` there to stop the server.
