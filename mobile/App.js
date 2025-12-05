import React from 'react';
import { View, Text, StyleSheet, ScrollView, TouchableOpacity } from 'react-native';
import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';

const Tab = createBottomTabNavigator();

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F3EFEA',
  },
  header: {
    backgroundColor: '#0E4C36',
    paddingTop: 40,
    paddingBottom: 20,
    paddingHorizontal: 20,
  },
  headerTitle: {
    color: 'white',
    fontSize: 24,
    fontWeight: 'bold',
  },
  headerSubtitle: {
    color: '#fff',
    fontSize: 12,
    marginTop: 4,
    opacity: 0.9,
  },
  screen: {
    flex: 1,
    padding: 16,
  },
  card: {
    backgroundColor: 'white',
    borderRadius: 8,
    padding: 16,
    marginBottom: 12,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 3,
    elevation: 3,
  },
  button: {
    backgroundColor: '#0E4C36',
    paddingVertical: 12,
    paddingHorizontal: 16,
    borderRadius: 6,
    marginTop: 12,
  },
  buttonText: {
    color: 'white',
    fontWeight: 'bold',
    textAlign: 'center',
  },
  title: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#0E4C36',
    marginBottom: 8,
  },
  text: {
    fontSize: 14,
    color: '#666',
    marginBottom: 4,
  },
});

function HomeScreen() {
  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.headerTitle}>🍄 Uyoga</Text>
        <Text style={styles.headerSubtitle}>Smart Mushroom Farming</Text>
      </View>
      <ScrollView style={styles.screen}>
        <View style={styles.card}>
          <Text style={styles.title}>Welcome!</Text>
          <Text style={styles.text}>Track your crops, connect with experts, and grow your business.</Text>
        </View>
        
        <View style={styles.card}>
          <Text style={styles.title}>🌡️ Quick Health Check</Text>
          <Text style={styles.text}>Check your crop health in seconds</Text>
          <TouchableOpacity style={styles.button}>
            <Text style={styles.buttonText}>Check Now</Text>
          </TouchableOpacity>
        </View>

        <View style={styles.card}>
          <Text style={styles.title}>👨‍🌾 Find Experts</Text>
          <Text style={styles.text}>Connect with verified farming experts</Text>
          <TouchableOpacity style={styles.button}>
            <Text style={styles.buttonText}>Browse</Text>
          </TouchableOpacity>
        </View>

        <View style={styles.card}>
          <Text style={styles.title}>📚 Learning Guides</Text>
          <Text style={styles.text}>Download growing guides for all levels</Text>
          <TouchableOpacity style={styles.button}>
            <Text style={styles.buttonText}>View Guides</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </View>
  );
}

function CropHealthScreen() {
  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.headerTitle}>🌡️ Crop Health</Text>
      </View>
      <ScrollView style={styles.screen}>
        <View style={styles.card}>
          <Text style={styles.title}>Monitor Your Crops</Text>
          <Text style={styles.text}>Coming soon: Mobile crop health assessment form</Text>
        </View>
      </ScrollView>
    </View>
  );
}

function ExpertsScreen() {
  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.headerTitle}>👨‍🌾 Experts</Text>
      </View>
      <ScrollView style={styles.screen}>
        <View style={styles.card}>
          <Text style={styles.title}>Expert Marketplace</Text>
          <Text style={styles.text}>Coming soon: Browse and connect with experts</Text>
        </View>
      </ScrollView>
    </View>
  );
}

function ProfileScreen() {
  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.headerTitle}>📊 Profile</Text>
      </View>
      <ScrollView style={styles.screen}>
        <View style={styles.card}>
          <Text style={styles.title}>Your Profile</Text>
          <Text style={styles.text}>Coming soon: View your dashboard and settings</Text>
        </View>
      </ScrollView>
    </View>
  );
}

export default function App() {
  return (
    <NavigationContainer>
      <Tab.Navigator
        screenOptions={{
          headerShown: false,
          tabBarActiveTintColor: '#0E4C36',
          tabBarInactiveTintColor: '#999',
        }}
      >
        <Tab.Screen name="Home" component={HomeScreen} />
        <Tab.Screen name="Crop Health" component={CropHealthScreen} />
        <Tab.Screen name="Experts" component={ExpertsScreen} />
        <Tab.Screen name="Profile" component={ProfileScreen} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}
