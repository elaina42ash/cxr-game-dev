using UnityEngine;
public sealed class AppLoop : MonoBehaviour {
    private void Start() { var screen = Resources.Load<GameObject>("PuzzleScreen"); if (screen != null) Instantiate(screen); }
}
