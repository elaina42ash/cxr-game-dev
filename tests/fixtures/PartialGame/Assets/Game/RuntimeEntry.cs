using UnityEngine;
public static class RuntimeEntry {
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    private static void BeforeScene() { Object.DontDestroyOnLoad(new GameObject("RuntimeRoot", typeof(AppLoop))); }
}
