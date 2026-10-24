using UnityEngine;
using UnityEngine.SceneManagement;
public sealed class FieldFlow : MonoBehaviour {
    [SerializeField] private Shooter shooter;
    [SerializeField] private CoinHud hud;
    private void Awake() {
        if (GameServices.Session == null) { enabled = false; return; }
        shooter.Initialize(GameServices.Config, GameServices.Session);
        hud.Bind(GameServices.Session);
    }
    private void OnApplicationPause(bool paused) { if (paused && GameServices.Session != null) GameServices.Save(); }
    public void ReturnToBoot() { GameServices.Save(); SceneManager.LoadScene("Boot"); }
}
