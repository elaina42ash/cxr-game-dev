using UnityEditor;
using UnityEngine;

namespace EditorUIFixture
{
    [CustomEditor(typeof(ItemDefinition)), CanEditMultipleObjects]
    public sealed class ItemDefinitionEditor : Editor
    {
        public override void OnInspectorGUI()
        {
            serializedObject.Update();
            EditorGUILayout.PropertyField(serializedObject.FindProperty("debugNote"));
            EditorGUILayout.PropertyField(serializedObject.FindProperty("itemId"));
            EditorGUILayout.PropertyField(serializedObject.FindProperty("icon"));
            EditorGUILayout.PropertyField(serializedObject.FindProperty("displayName"));
            EditorGUILayout.PropertyField(serializedObject.FindProperty("maxStack"), new GUIContent("Max Stack"));
            EditorGUILayout.PropertyField(serializedObject.FindProperty("description"));
            serializedObject.ApplyModifiedProperties();
        }
    }
}
