using UnityEngine;
using UnityEngine.UI;
public sealed class CoinHud : MonoBehaviour {
    [SerializeField] private Text coins;
    private SessionState state;
    public void Bind(SessionState session) { state = session; state.CoinsChanged += Refresh; Refresh(state.Coins); }
    private void Refresh(int value) { coins.text = value.ToString(); }
    private void OnDestroy() { if (state != null) state.CoinsChanged -= Refresh; }
}
