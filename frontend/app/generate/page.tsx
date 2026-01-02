"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"
import { Loader2, Sparkles, CheckCircle2 } from "lucide-react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Textarea } from "@/components/ui/textarea"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { dietPlanApi, type DietPlanRequest } from "@/lib/api"

export default function GeneratePage() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [dietPlan, setDietPlan] = useState<any>(null)
  const [formData, setFormData] = useState<DietPlanRequest>({
    user_query: "",
    user_profile: {},
    top_k: 10,
  })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setDietPlan(null)

    try {
      const response = await dietPlanApi.generate(formData)
      setDietPlan(response.diet_plan)
    } catch (error) {
      console.error("Error generating diet plan:", error)
      alert("Error generating diet plan. Please try again.")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="container mx-auto px-4 py-8 max-w-4xl">
        {/* Header */}
        <div className="text-center mb-8 animate-fade-in">
          <h1 className="text-3xl md:text-4xl font-bold mb-3">Generate Your Diet Plan</h1>
          <p className="text-lg text-gray-600">
            Tell us what you need and we'll create a personalized plan powered by AI
          </p>
        </div>

        {/* Form Card */}
        <Card className="mb-6 shadow-lg">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Sparkles className="h-5 w-5 text-primary" />
              Plan Details
            </CardTitle>
            <CardDescription>
              Be as specific as possible about your goals and preferences
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-6">
              <div className="space-y-2">
                <Label htmlFor="query">What kind of diet plan are you looking for?</Label>
                <Textarea
                  id="query"
                  placeholder="e.g., I need a vegetarian meal plan for weight loss that fits my busy schedule..."
                  rows={4}
                  value={formData.user_query}
                  onChange={(e) => setFormData({ ...formData, user_query: e.target.value })}
                  required
                  className="resize-none"
                />
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="space-y-2">
                  <Label htmlFor="age">Age</Label>
                  <Input
                    id="age"
                    type="number"
                    placeholder="e.g., 30"
                    value={formData.user_profile.age || ""}
                    onChange={(e) =>
                      setFormData({
                        ...formData,
                        user_profile: {
                          ...formData.user_profile,
                          age: e.target.value ? parseInt(e.target.value) : undefined,
                        },
                      })
                    }
                  />
                </div>

                <div className="space-y-2">
                  <Label htmlFor="gender">Gender</Label>
                  <Select
                    value={formData.user_profile.gender || ""}
                    onValueChange={(value) =>
                      setFormData({
                        ...formData,
                        user_profile: { ...formData.user_profile, gender: value },
                      })
                    }
                  >
                    <SelectTrigger>
                      <SelectValue placeholder="Select gender" />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="male">Male</SelectItem>
                      <SelectItem value="female">Female</SelectItem>
                      <SelectItem value="other">Other</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="height">Height (cm)</Label>
                  <Input
                    id="height"
                    type="number"
                    placeholder="e.g., 175"
                    value={formData.user_profile.height_cm || ""}
                    onChange={(e) =>
                      setFormData({
                        ...formData,
                        user_profile: {
                          ...formData.user_profile,
                          height_cm: e.target.value ? parseInt(e.target.value) : undefined,
                        },
                      })
                    }
                  />
                </div>

                <div className="space-y-2">
                  <Label htmlFor="weight">Weight (kg)</Label>
                  <Input
                    id="weight"
                    type="number"
                    placeholder="e.g., 70"
                    value={formData.user_profile.weight_kg || ""}
                    onChange={(e) =>
                      setFormData({
                        ...formData,
                        user_profile: {
                          ...formData.user_profile,
                          weight_kg: e.target.value ? parseFloat(e.target.value) : undefined,
                        },
                      })
                    }
                  />
                </div>
              </div>

              <Button
                type="submit"
                className="w-full"
                size="lg"
                disabled={loading || !formData.user_query}
              >
                {loading ? (
                  <>
                    <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    Generating...
                  </>
                ) : (
                  <>
                    <Sparkles className="mr-2 h-4 w-4" />
                    Generate Plan
                  </>
                )}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Results Card */}
        {dietPlan && (
          <Card className="shadow-lg animate-fade-in">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <CheckCircle2 className="h-5 w-5 text-green-600" />
                Your Personalized Diet Plan
              </CardTitle>
              <CardDescription>Generated just for you</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="bg-gray-50 rounded-lg p-4 max-h-96 overflow-y-auto">
                <pre className="text-sm font-mono whitespace-pre-wrap">
                  {JSON.stringify(dietPlan, null, 2)}
                </pre>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}

