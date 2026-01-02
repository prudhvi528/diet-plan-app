"use client"

import Link from "next/link"
import { PlusCircle, User, History, TrendingUp, Sparkles } from "lucide-react"
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function DashboardPage() {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        {/* Hero Section - LinkedIn-inspired */}
        <div className="text-center mb-12 animate-fade-in">
          <h1 className="text-4xl md:text-5xl font-bold mb-4 bg-gradient-to-r from-primary to-primary/60 bg-clip-text text-transparent">
            Welcome to Your Diet Plan
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Personalized nutrition planning powered by AI. Get meal plans tailored to your lifestyle, goals, and preferences.
          </p>
        </div>

        {/* Action Cards Grid - Professional Layout */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
          {/* Generate New Plan Card */}
          <Card className="hover-lift border-2 border-primary/20 hover:border-primary/40 transition-all">
            <CardHeader>
              <div className="flex items-center gap-3 mb-2">
                <div className="p-2 bg-primary/10 rounded-lg">
                  <PlusCircle className="h-6 w-6 text-primary" />
                </div>
                <CardTitle className="text-xl">Generate New Plan</CardTitle>
              </div>
              <CardDescription>
                Create a personalized diet plan based on your profile, preferences, and goals.
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="flex items-center gap-2 text-sm text-gray-600 mb-4">
                <Sparkles className="h-4 w-4" />
                <span>AI-Powered Recommendations</span>
              </div>
            </CardContent>
            <CardFooter>
              <Link href="/generate" className="w-full">
                <Button className="w-full" size="lg">
                  Get Started
                </Button>
              </Link>
            </CardFooter>
          </Card>

          {/* Complete Profile Card */}
          <Card className="hover-lift">
            <CardHeader>
              <div className="flex items-center gap-3 mb-2">
                <div className="p-2 bg-blue-100 rounded-lg">
                  <User className="h-6 w-6 text-blue-600" />
                </div>
                <CardTitle className="text-xl">Complete Your Profile</CardTitle>
              </div>
              <CardDescription>
                Help us understand your preferences to provide better recommendations.
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                <div className="flex items-center justify-between text-sm">
                  <span className="text-gray-600">Profile Completion</span>
                  <span className="font-medium">60%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-blue-600 h-2 rounded-full" style={{ width: "60%" }}></div>
                </div>
              </div>
            </CardContent>
            <CardFooter>
              <Link href="/onboarding" className="w-full">
                <Button variant="outline" className="w-full" size="lg">
                  Update Profile
                </Button>
              </Link>
            </CardFooter>
          </Card>

          {/* Recent Plans Card */}
          <Card className="hover-lift">
            <CardHeader>
              <div className="flex items-center gap-3 mb-2">
                <div className="p-2 bg-green-100 rounded-lg">
                  <History className="h-6 w-6 text-green-600" />
                </div>
                <CardTitle className="text-xl">Recent Plans</CardTitle>
              </div>
              <CardDescription>
                View and manage your previously generated diet plans.
              </CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-gray-500 text-center py-4">
                No plans yet. Generate your first plan to get started!
              </p>
            </CardContent>
            <CardFooter>
              <Button variant="ghost" className="w-full" disabled>
                View History
              </Button>
            </CardFooter>
          </Card>
        </div>

        {/* Stats Section - LinkedIn-style */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <Card>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600">Total Plans</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold">0</div>
              <p className="text-xs text-gray-500 mt-1">Start generating plans</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600">This Week</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold">0</div>
              <p className="text-xs text-gray-500 mt-1">Plans generated</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600">Progress</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex items-center gap-2">
                <TrendingUp className="h-5 w-5 text-green-600" />
                <span className="text-3xl font-bold">Ready</span>
              </div>
              <p className="text-xs text-gray-500 mt-1">To start your journey</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}

