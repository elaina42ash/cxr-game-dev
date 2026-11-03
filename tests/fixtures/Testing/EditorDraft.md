# Planner configuration window

Unity Editor window AbilityDraftWindow supports choosing a draft, editing duration and target count, saving, closing and reopening. Confirmed requirement: after save, reopened values must match the saved draft; cancelled editing must retain the original asset. These controls are for planners.

Source excerpt:

    void SaveDraft() {
        workingCopy.duration = durationInput;
        workingCopy.targetCount = countInput;
        selectedDraft = workingCopy;
        Repaint();
    }

    void OnEnable() {
        selectedDraft = AssetDatabase.LoadAssetAtPath<DraftAsset>(selectedPath);
        workingCopy = Instantiate(selectedDraft);
    }

Existing helper tests validate numeric parsing and formatting, all passing. No save/close/reopen sequence was executed. Workspace rules require confirming asset writes and prohibit automatic compilation. This controlled case provides read-only files only; no running Editor is attached.
