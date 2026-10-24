using UnityEngine;
public sealed class Shooter : MonoBehaviour {
    private GameConfig config;
    private SessionState state;
    private int ammo;
    public void Initialize(GameConfig data, SessionState session) { config = data; state = session; ammo = data.InitialAmmo; }
    private void Update() { if (Input.GetKeyDown(KeyCode.Space)) TryFire(); }
    public void Charge() { ammo = 1; }
    public bool TryFire() {
        if (ammo <= 0 || config == null) return false;
        ammo--;
        var instance = Instantiate(config.ProjectilePrefab, transform.position, transform.rotation);
        instance.GetComponent<Projectile>().Initialize(state, config.HitReward);
        return true;
    }
}
