"use client";

import { useState } from "react";
import {
	GraduationCap,
	Download,
	RefreshCw,
	Play,
	Square,
	Zap,
	Globe,
	FileSpreadsheet,
	Rocket,
	Filter,
	CheckCircle2,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Input } from "@/components/ui/input";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";

const sampleCourses = [
	{
		id: 1,
		title: "Complete Android Development Masterclass",
		category: "Development",
		price: "Free",
		expires: "2 days",
	},
	{ id: 2, title: "React Native - Build Mobile Apps", category: "Development", price: "$94.99", expires: "5 hours" },
	{ id: 3, title: "Flutter & Dart - Complete Guide", category: "Development", price: "Free", expires: "1 day" },
	{ id: 4, title: "Kotlin for Android Developers", category: "Development", price: "Free", expires: "3 days" },
	{ id: 5, title: "iOS App Development with Swift", category: "Development", price: "$84.99", expires: "12 hours" },
];

export function CourseRedeemer() {
	const [selectedCourses, setSelectedCourses] = useState<number[]>([]);

	const toggleCourse = (id: number) => {
		setSelectedCourses((prev) => (prev.includes(id) ? prev.filter((c) => c !== id) : [...prev, id]));
	};

	return (
		<div className="flex flex-col min-h-screen">
			{/* Header */}
			<header className="bg-linear-to-r from-emerald-600 via-teal-600 to-cyan-600 py-6 px-8 shadow-xl">
				<div className="flex items-center justify-center gap-3">
					<GraduationCap className="h-10 w-10 text-white" />
					<div className="text-center">
						<h1 className="text-3xl font-bold text-white tracking-tight">Auto Udemy - Free Course Redeemer</h1>
						<p className="text-emerald-100 text-sm mt-1">Discover and redeem free Udemy courses from Couponami</p>
					</div>
				</div>
			</header>

			{/* Main Content */}
			<div className="flex-1 p-6 space-y-6">
				{/* Select Category Card */}
				<Card className="border-0 bg-slate-800/50 backdrop-blur-sm shadow-2xl">
					<CardHeader className="border-b border-slate-700/50">
						<CardTitle className="text-lg font-semibold text-emerald-400 flex items-center gap-2">
							<Filter className="h-5 w-5" />
							Select Category
						</CardTitle>
					</CardHeader>
					<CardContent className="pt-6">
						<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
							{/* Category Group */}
							<div className="space-y-2">
								<Label className="text-slate-300">Category Group</Label>
								<Select defaultValue="development">
									<SelectTrigger className="bg-slate-700/50 border-slate-600 text-white focus:ring-emerald-500">
										<SelectValue />
									</SelectTrigger>
									<SelectContent className="bg-slate-800 border-slate-700">
										<SelectItem value="development">Development</SelectItem>
										<SelectItem value="business">Business</SelectItem>
										<SelectItem value="design">Design</SelectItem>
										<SelectItem value="marketing">Marketing</SelectItem>
									</SelectContent>
								</Select>
							</div>

							{/* Specific Category */}
							<div className="space-y-2">
								<Label className="text-slate-300">Specific Category</Label>
								<Select defaultValue="android">
									<SelectTrigger className="bg-slate-700/50 border-slate-600 text-white focus:ring-emerald-500">
										<SelectValue />
									</SelectTrigger>
									<SelectContent className="bg-slate-800 border-slate-700">
										<SelectItem value="android">Android</SelectItem>
										<SelectItem value="ios">iOS</SelectItem>
										<SelectItem value="web">Web Development</SelectItem>
										<SelectItem value="python">Python</SelectItem>
									</SelectContent>
								</Select>
							</div>

							{/* Pages per load */}
							<div className="space-y-2">
								<Label className="text-slate-300">Pages per load</Label>
								<Input
									type="number"
									defaultValue={3}
									className="bg-slate-700/50 border-slate-600 text-white focus:ring-emerald-500"
								/>
							</div>

							{/* Load Courses Button */}
							<div className="space-y-2">
								<Label className="text-transparent">Action</Label>
								<Button className="w-full bg-linear-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-semibold shadow-lg shadow-blue-500/30">
									<Download className="mr-2 h-4 w-4" />
									Load Courses
								</Button>
							</div>
						</div>

						<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-6">
							{/* Show Only Paid Courses */}
							<div className="flex items-center space-x-3">
								<Checkbox id="paid" className="border-slate-500 data-[state=checked]:bg-amber-500" />
								<Label htmlFor="paid" className="text-slate-300 cursor-pointer">
									Show Only Paid Courses
								</Label>
							</div>

							{/* Load All Paid Courses */}
							<Button className="bg-linear-to-r from-orange-500 to-amber-500 hover:from-orange-600 hover:to-amber-600 text-white font-semibold shadow-lg shadow-orange-500/30">
								<Zap className="mr-2 h-4 w-4" />
								Load All Paid Courses
							</Button>

							{/* From Date */}
							<div className="space-y-2">
								<Label className="text-slate-300">From Date (YYYY-MM-DD)</Label>
								<Input type="date" className="bg-slate-700/50 border-slate-600 text-white focus:ring-emerald-500" />
							</div>

							{/* Apply Date Filter */}
							<Button className="bg-linear-to-r from-cyan-500 to-blue-500 hover:from-cyan-600 hover:to-blue-600 text-white font-semibold shadow-lg shadow-cyan-500/30">
								<Filter className="mr-2 h-4 w-4" />
								Apply Date Filter
							</Button>
						</div>

						{/* Status */}
						<div className="mt-6 text-center">
							<Badge variant="outline" className="border-emerald-500/50 text-emerald-400 px-4 py-1">
								Status: Loaded 4 category groups
							</Badge>
						</div>
					</CardContent>
				</Card>

				{/* Available Courses Table */}
				<Card className="border-0 bg-slate-800/50 backdrop-blur-sm shadow-2xl flex-1">
					<CardHeader className="border-b border-slate-700/50">
						<CardTitle className="text-lg font-semibold text-cyan-400 flex items-center gap-2">
							<GraduationCap className="h-5 w-5" />
							Available Courses
						</CardTitle>
					</CardHeader>
					<CardContent className="p-0">
						<Table>
							<TableHeader>
								<TableRow className="border-slate-700/50 hover:bg-slate-700/30">
									<TableHead className="text-slate-400 w-12">#</TableHead>
									<TableHead className="text-slate-400">Course Title</TableHead>
									<TableHead className="text-slate-400">Category</TableHead>
									<TableHead className="text-slate-400">Price</TableHead>
									<TableHead className="text-slate-400">Expires</TableHead>
									<TableHead className="text-slate-400 w-12">Select</TableHead>
								</TableRow>
							</TableHeader>
							<TableBody>
								{sampleCourses.map((course) => (
									<TableRow
										key={course.id}
										className="border-slate-700/50 hover:bg-slate-700/30 cursor-pointer"
										onClick={() => toggleCourse(course.id)}
									>
										<TableCell className="text-slate-300 font-medium">{course.id}</TableCell>
										<TableCell className="text-white font-medium">{course.title}</TableCell>
										<TableCell>
											<Badge className="bg-indigo-500/20 text-indigo-300 border-indigo-500/30">{course.category}</Badge>
										</TableCell>
										<TableCell>
											<Badge
												className={
													course.price === "Free"
														? "bg-emerald-500/20 text-emerald-300 border-emerald-500/30"
														: "bg-amber-500/20 text-amber-300 border-amber-500/30"
												}
											>
												{course.price}
											</Badge>
										</TableCell>
										<TableCell className="text-slate-400">{course.expires}</TableCell>
										<TableCell>
											<Checkbox
												checked={selectedCourses.includes(course.id)}
												className="border-slate-500 data-[state=checked]:bg-emerald-500"
											/>
										</TableCell>
									</TableRow>
								))}
							</TableBody>
						</Table>
					</CardContent>
				</Card>
			</div>

			{/* Bottom Action Bar */}
			<footer className="bg-slate-800/80 backdrop-blur-sm border-t border-slate-700/50 p-4">
				<div className="flex flex-wrap items-center justify-center gap-3">
					<Button className="bg-linear-to-r from-emerald-500 to-green-500 hover:from-emerald-600 hover:to-green-600 text-white font-semibold shadow-lg shadow-emerald-500/30">
						<CheckCircle2 className="mr-2 h-4 w-4" />
						Redeem Selected
					</Button>

					<Button className="bg-linear-to-r from-teal-500 to-cyan-500 hover:from-teal-600 hover:to-cyan-600 text-white font-semibold shadow-lg shadow-teal-500/30">
						<Filter className="mr-2 h-4 w-4" />
						Find Filtered
					</Button>

					<Button className="bg-linear-to-r from-green-500 to-emerald-500 hover:from-green-600 hover:to-emerald-600 text-white font-semibold shadow-lg shadow-green-500/30">
						<Play className="mr-2 h-4 w-4" />
						Start Auto-Redeem
					</Button>

					<Button className="bg-linear-to-r from-amber-500 to-orange-500 hover:from-amber-600 hover:to-orange-600 text-white font-semibold shadow-lg shadow-amber-500/30">
						<Square className="mr-2 h-4 w-4" />
						Stop Auto Redeem
					</Button>

					<Button className="bg-linear-to-r from-blue-500 to-indigo-500 hover:from-blue-600 hover:to-indigo-600 text-white font-semibold shadow-lg shadow-blue-500/30">
						<Rocket className="mr-2 h-4 w-4" />
						Auto-Redeem All
					</Button>

					<Button className="bg-linear-to-r from-fuchsia-500 to-pink-500 hover:from-fuchsia-600 hover:to-pink-600 text-white font-semibold shadow-lg shadow-fuchsia-500/30">
						<Zap className="mr-2 h-4 w-4" />
						Multi-Thread
					</Button>

					<Button className="bg-linear-to-r from-amber-600 to-yellow-500 hover:from-amber-700 hover:to-yellow-600 text-white font-semibold shadow-lg shadow-amber-500/30">
						<Globe className="mr-2 h-4 w-4" />
						Open Browser
					</Button>

					<Button className="bg-linear-to-r from-cyan-500 to-teal-500 hover:from-cyan-600 hover:to-teal-600 text-white font-semibold shadow-lg shadow-cyan-500/30">
						<RefreshCw className="mr-2 h-4 w-4" />
						Refresh Courses
					</Button>

					<Button className="bg-linear-to-r from-rose-500 to-red-500 hover:from-rose-600 hover:to-red-600 text-white font-semibold shadow-lg shadow-rose-500/30">
						<FileSpreadsheet className="mr-2 h-4 w-4" />
						Export CSV
					</Button>
				</div>

				<div className="flex items-center justify-center gap-6 mt-4 text-sm">
					<div className="flex items-center space-x-2">
						<Checkbox id="chrome" className="border-slate-500 data-[state=checked]:bg-cyan-500" />
						<Label htmlFor="chrome" className="text-slate-400 cursor-pointer">
							Use Chrome Browser
						</Label>
					</div>
					<div className="flex items-center space-x-2">
						<Checkbox id="autoenroll" className="border-slate-500 data-[state=checked]:bg-emerald-500" />
						<Label htmlFor="autoenroll" className="text-slate-400 cursor-pointer">
							Auto-Enroll
						</Label>
					</div>
					<div className="flex items-center space-x-2">
						<Label className="text-slate-400">Threads:</Label>
						<Select defaultValue="2">
							<SelectTrigger className="w-20 h-8 bg-slate-700/50 border-slate-600 text-white text-sm">
								<SelectValue />
							</SelectTrigger>
							<SelectContent className="bg-slate-800 border-slate-700">
								<SelectItem value="1">1</SelectItem>
								<SelectItem value="2">2</SelectItem>
								<SelectItem value="4">4</SelectItem>
								<SelectItem value="8">8</SelectItem>
							</SelectContent>
						</Select>
					</div>
				</div>

				<p className="text-center text-xs text-slate-500 mt-3">
					💡 Tip: Use &apos;Multi-Thread Auto-Redeem&apos; for faster processing with concurrent browser tabs
				</p>
			</footer>
		</div>
	);
}
