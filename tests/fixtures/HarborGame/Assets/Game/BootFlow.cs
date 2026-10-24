using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;
public sealed class BootFlow : MonoBehaviour {
    private IEnumerator Start() {
        yield return GameServices.LoadRoutine();
        yield return SceneManager.LoadSceneAsync("Field");
    }
}
