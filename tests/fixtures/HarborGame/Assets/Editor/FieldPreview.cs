#if UNITY_EDITOR
using UnityEditor;
using UnityEditor.SceneManagement;
public static class FieldPreview {
    [MenuItem("Tools/Preview Field")]
    public static void PlayField() {
        EditorSceneManager.OpenScene("Assets/Scenes/Field.unity");
        EditorApplication.isPlaying = true;
    }
}
#endif
