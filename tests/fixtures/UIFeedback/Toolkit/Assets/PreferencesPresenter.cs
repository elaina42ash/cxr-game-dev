using UnityEngine;
using UnityEngine.UIElements;

public sealed class PreferencesPresenter : MonoBehaviour
{
    public UIDocument Document;
    public PreferencesService Service;
    private Button apply;
    private Toggle sound;
    private Label result;
    private int viewCycle;
    private int latestRequest;

    private void OnEnable()
    {
        viewCycle++;
        VisualElement root = Document.rootVisualElement;
        apply = root.Q<Button>("apply");
        sound = root.Q<Toggle>("sound");
        result = root.Q<Label>("result");
        sound.SetValueWithoutNotify(Service.SoundEnabled);
        sound.RegisterValueChangedCallback(HandleSoundChanged);
        apply.clicked += HandleApply;
    }

    private void OnDisable()
    {
        viewCycle++;
        apply.clicked -= HandleApply;
        sound.UnregisterValueChangedCallback(HandleSoundChanged);
        apply = null;
        sound = null;
        result = null;
    }

    private void HandleSoundChanged(ChangeEvent<bool> change)
    {
        Service.SetSoundEnabled(change.newValue);
        Service.PlayCue("ui.toggle");
    }

    private async void HandleApply()
    {
        int cycle = viewCycle;
        int request = ++latestRequest;
        PreferencesService owner = Service;
        owner.PlayCue("ui.click");
        bool saved = await owner.SaveAsync();
        if (saved) owner.PlayCue("ui.saved");
        if (this == null || !isActiveAndEnabled || cycle != viewCycle || request != latestRequest) return;
        result.text = saved ? "已保存" : "保存失败";
    }
}
