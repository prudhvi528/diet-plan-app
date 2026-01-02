import { Header } from "@/components/layout/Header"

export default function GenerateLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <>
      <Header />
      {children}
    </>
  )
}

