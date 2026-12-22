---
kind: Workflow
status: Source review
checked: 2026-12-20
days: 60
tech: Godot, GDScript
tags: menu keyboard navigation focus gamepad dpad controller inaccessible accessibility inventory modal buttons tab
---
# Fix a menu that needs a mouse click

If a menu ignores the controller until the first click, inspect initial focus. If focus jumps across columns, inspect the neighbours.

1. Set interactive controls to focus mode All. Give a visible enabled button focus when the menu opens. In Godot 4, try `$StartButton.grab_focus.call_deferred()` in the menu’s `_ready()` for its first appearance.
2. Define directional neighbours where layout alone is ambiguous. Check Tab and Shift+Tab order separately. Give the focused control a visible outline.
3. Save the opener before showing a dialog. Focus a dialog action on entry. On close, restore focus to the opener or a visible fallback if the opener was removed.

## Test without a mouse

Start cold, open settings, change a value, cancel and reopen. Watch the focus indicator at each step. Repeat with one disabled action and a hidden row. Verify that dialog input never activates gameplay underneath.

Based on [Godot’s focus guide](https://docs.godotengine.org/en/stable/tutorials/ui/gui_navigation.html). The dialog sequence is a proposed regression test.
