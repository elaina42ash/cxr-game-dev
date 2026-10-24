using UnityEngine;
public sealed class Projectile : MonoBehaviour {
    private SessionState state;
    private int reward;
    private bool resolved;
    public void Initialize(SessionState session, int amount) { state = session; reward = amount; resolved = false; }
    private void OnTriggerEnter(Collider other) {
        if (resolved || !other.CompareTag("RewardTarget")) return;
        resolved = true;
        state.AddCoins(reward);
        Destroy(gameObject);
    }
}
